# No network in unit tests

Flag a unit test that does any of these:

- Calls `requests` or `httpx`.
- Opens a URL with `urllib`.
- Connects a socket.
- Contains a URL that starts with `http`.
