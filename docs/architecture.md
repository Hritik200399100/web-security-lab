# Architecture

## Components
- **Flask application (`app.py`)** — routes, demo session handling, localhost request guard, and SQLite access.
- **SQLite database (`lab.db`)** — generated locally with seeded demo users and notes.
- **Jinja templates (`templates/`)** — page rendering; the search template intentionally demonstrates unsafe output handling.
- **Static assets (`static/`)** — stylesheet.
- **Regression tests (`tests/`)** — Flask test-client checks using a temporary SQLite database.
- **GitHub Actions** — compilation and tests across Python 3.10–3.13.

## Request flow
1. Browser sends a request to the Flask development server.
2. Request guard rejects non-loopback client addresses.
3. Route reads session and request data.
4. Route interacts with SQLite where required.
5. Jinja renders the response.

## Safety design
The server binds to `127.0.0.1` and rejects non-loopback requests. Selected application-layer controls are intentionally insecure for controlled learning. This network boundary is a guardrail, not a substitute for isolation: do not expose the process through a proxy, tunnel, or port forward.
