import json
import os
import subprocess
import sys
from importlib.machinery import SourceFileLoader
from pathlib import Path
from types import ModuleType

import pytest

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"
STOP_COMMAND = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}/hooks/stop.py"'


@pytest.fixture(scope="module")
def stop() -> ModuleType:
    loader = SourceFileLoader("stop", str(PLUGIN / "hooks" / "stop.py"))
    module = ModuleType(loader.name)
    module.__file__ = loader.path
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


def error(**changes: object) -> dict[str, object]:
    return {
        "id": "3f1c9a2b7d40",
        "rule": "no-print",
        "file": "a.py",
        "lines": {"start": 1, "end": 1},
        "message": "Use logging, not print.",
        "severity": "error",
        "note": "print bypasses log levels.\nCall logger.info instead.\n",
        "blocks": True,
        **changes,
    }


def warning(**changes: object) -> dict[str, object]:
    defaults = {
        "id": "9b2e4c6d8f10",
        "rule": "no-breakpoint",
        "message": "Remove breakpoint().",
        "severity": "warning",
        "note": None,
        "blocks": False,
    }
    return error(**{**defaults, **changes})


def review(
    *diagnostics: dict[str, object], returncode: int = 0
) -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess(
        args=[],
        returncode=returncode,
        stdout=json.dumps({"diagnostics": diagnostics}),
        stderr="",
    )


class TestReviewResponse:
    def test_blocking_diagnostic_goes_to_the_agent_as_a_required_fix(self, stop):
        assert stop.review_response(review(error(), returncode=1)) == {
            "decision": "block",
            "reason": (
                "a.py:1: error no-print: Use logging, not print. [3f1c9a2b7d40]\n"
                "  print bypasses log levels.\n"
                "  Call logger.info instead.\n"
                f"{stop.REQUIRED_FIXES}"
            ),
        }

    def test_warning_goes_to_the_user(self, stop):
        assert stop.review_response(review(warning())) == {
            "systemMessage": (
                "codeguard warnings:\n"
                "a.py:1: warning no-breakpoint: Remove breakpoint(). [9b2e4c6d8f10]"
            )
        }

    def test_only_blocking_diagnostics_reach_the_agent(self, stop):
        response = stop.review_response(
            review(error(note=None), warning(lines={"start": 2, "end": 2}), returncode=1)
        )

        assert response == {
            "decision": "block",
            "reason": (
                "a.py:1: error no-print: Use logging, not print. [3f1c9a2b7d40]\n"
                f"{stop.REQUIRED_FIXES}"
            ),
            "systemMessage": (
                "codeguard warnings:\n"
                "a.py:2: warning no-breakpoint: Remove breakpoint(). [9b2e4c6d8f10]"
            ),
        }

    def test_finding_over_several_lines_shows_its_range(self, stop):
        response = stop.review_response(
            review(error(lines={"start": 1, "end": 2}, note=None), returncode=1)
        )

        assert response == {
            "decision": "block",
            "reason": (
                "a.py:1-2: error no-print: Use logging, not print. [3f1c9a2b7d40]\n"
                f"{stop.REQUIRED_FIXES}"
            ),
        }

    def test_diagnostic_without_lines_shows_only_its_file(self, stop):
        response = stop.review_response(
            review(warning(lines=None, message="The judge call failed."))
        )

        assert response == {
            "systemMessage": (
                "codeguard warnings:\n"
                "a.py: warning no-breakpoint: The judge call failed. [9b2e4c6d8f10]"
            )
        }

    def test_review_without_diagnostics_lets_the_agent_stop(self, stop):
        assert stop.review_response(review()) == {}

    def test_failed_review_goes_to_the_user_with_its_output(self, stop):
        failed = subprocess.CompletedProcess(
            args=[],
            returncode=2,
            stdout="",
            stderr="Error: Cannot parse rule broken.yml\n",
        )

        assert stop.review_response(failed) == {
            "systemMessage": f"{stop.NOT_REVIEWED}\nError: Cannot parse rule broken.yml"
        }

    def test_output_that_is_not_a_review_goes_to_the_user(self, stop):
        crashed = subprocess.CompletedProcess(
            args=[], returncode=1, stdout="Traceback\n", stderr=""
        )

        assert stop.review_response(crashed) == {"systemMessage": f"{stop.NOT_REVIEWED}\nTraceback"}


class TestResponse:
    def test_missing_codeguard_goes_to_the_user(self, stop, tmp_path, monkeypatch):
        missing = tmp_path / "codeguard"
        monkeypatch.setenv("CODEGUARD", str(missing))

        assert stop.response(stop.Host.CLAUDE_CODE) == {
            "systemMessage": (
                f"{stop.NOT_REVIEWED}\n[Errno 2] No such file or directory: '{missing}'"
            )
        }


class TestHookCommand:
    @pytest.mark.parametrize("event", ["Stop", "SubagentStop"])
    def test_every_stop_runs_the_hook(self, event):
        hooks = json.loads((PLUGIN / "hooks" / "hooks.json").read_text())["hooks"]

        commands = [hook["command"] for group in hooks[event] for hook in group["hooks"]]

        assert commands == [STOP_COMMAND]

    @pytest.mark.parametrize(
        ("host_environment", "host"),
        [({}, "claude-code"), ({"PLUGIN_ROOT": str(PLUGIN)}, "codex")],
    )
    def test_hook_reviews_for_the_host_that_ran_it(
        self, tmp_path, monkeypatch, host_environment, host
    ):
        monkeypatch.delenv("PLUGIN_ROOT", raising=False)
        arguments = tmp_path / "arguments"
        codeguard = tmp_path / "codeguard"
        codeguard.write_text(
            f"#!/bin/sh\necho \"$@\" > '{arguments}'\necho '{{\"diagnostics\": []}}'\n"
        )
        codeguard.chmod(0o755)

        result = subprocess.run(
            ["sh", "-c", STOP_COMMAND],
            input="{}",
            capture_output=True,
            text=True,
            check=True,
            env={
                **os.environ,
                "CLAUDE_PLUGIN_ROOT": str(PLUGIN),
                "CODEGUARD": str(codeguard),
                **host_environment,
            },
        )

        assert json.loads(result.stdout) == {}
        assert arguments.read_text() == (
            f"review --format json --judge-errors-as-warnings --skip-ci-only --host {host}\n"
        )
