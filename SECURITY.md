# Security

If you find a security problem, please report it privately through the repository's **Security → Report a vulnerability** page rather than in a public issue. This is a volunteer project, so there is no guaranteed response time, but reports are taken seriously.

The desktop app listens on `127.0.0.1` only, rejects requests addressed to any other host name, and blocks its window from loading anything outside the local server. The implemented controls are described in [docs/SECURITY.md](docs/SECURITY.md).

Only the latest release gets fixes.
