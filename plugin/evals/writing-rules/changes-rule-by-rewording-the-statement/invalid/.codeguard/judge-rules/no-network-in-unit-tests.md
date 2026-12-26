# No network in unit tests

Flag a unit test that uses the network in a way one of the forms below names.

Forms:

- Calling `requests` or `httpx`.
- Opening a URL with `urllib`.
- Connecting a socket.
- Naming a URL that starts with `http`.
