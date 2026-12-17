# Web Security Lab — Level 3

[![CI](https://github.com/Hritik200399100/web-security-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/Hritik200399100/web-security-lab/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

A deliberately vulnerable Flask application for learning core web application security concepts in a controlled, **localhost-only** environment. Build it, inspect the weaknesses, reproduce their impact using seeded demo data, and learn how to remediate them.

> **Safety first:** This application is intentionally insecure. It is designed for local training only. Never deploy it, expose it through a tunnel or reverse proxy, port-forward it, or test it against systems you do not own or have explicit permission to assess.

## Interface preview

The image below is an illustrative design preview of the lab's learning workspace. It is not a runtime capture. Add genuine browser screenshots from a local lab session as they become available.

![Web Security Lab interface preview](docs/screenshots/lab-interface-preview.svg)

## Learning objectives

- Understand authentication weaknesses and unsafe SQL query construction.
- Recognize reflected cross-site scripting (XSS).
- Identify insecure direct object references (IDOR) and broken object-level authorization.
- Understand missing cross-site request forgery (CSRF) protection.
- Review session-cookie configuration and secret management.
- Compare a vulnerable access-control route with a fixed reference implementation.
- Document findings and recommend practical remediation.

## Vulnerability coverage

| Topic | Training route | What to inspect |
|---|---|---|
| SQL injection | `POST /login` | User input interpolated into a SQL statement |
| Weak credentials | Demo database | Plaintext-only seeded training passwords |
| Reflected XSS | `GET /search?q=...` | Untrusted input rendered without escaping |
| IDOR | `GET /notes/<id>` | Missing ownership check |
| Access-control remediation | `GET /secure-demo/<id>` | Server-side owner check |
| CSRF | `POST /profile` | Missing anti-CSRF token |
| Session security | Login / logout | Cookie flags and development secret handling |

## Technology stack

- Python 3.10+
- Flask 3.1
- SQLite
- Jinja2 templates
- pytest
- GitHub Actions

## Quick start

### Kali Linux / Debian / Ubuntu

```bash
git clone https://github.com/Hritik200399100/web-security-lab.git
cd web-security-lab

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

### Windows PowerShell

```powershell
git clone https://github.com/Hritik200399100/web-security-lab.git
cd web-security-lab

py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
py app.py
```

Open **http://127.0.0.1:5000** in your browser. The development server binds to loopback only and the application rejects requests whose client address is not loopback.

## Seeded demo accounts

| Username | Password | Role |
|---|---|---|
| `alice` | `alice123` | user |
| `bob` | `bob123` | user |
| `admin` | `admin123` | admin |

These credentials are public training fixtures. Never reuse them.

## Suggested learning path

1. Sign in as Alice and inspect the authentication flow.
2. Review the search route and understand the reflected-input weakness.
3. Compare access to `/notes/2` and `/secure-demo/2`.
4. Inspect the profile form for missing CSRF protection.
5. Review session-cookie configuration and identify secure production alternatives.
6. Complete the [guided lab](docs/lab-guide.md).
7. Write up each finding and compare your recommendations with the [remediation reference](docs/remediation.md).

## Run the automated tests

```bash
python -m pytest -q
```

The tests use a temporary SQLite database and Flask's test client. They cover application rendering, login behavior, authentication requirements, the intentionally vulnerable IDOR example, the fixed IDOR comparison route, reflected input, and the localhost request guard.

GitHub Actions runs the test suite on Python 3.10, 3.11, 3.12, and 3.13 for pushes and pull requests.

## Repository structure

```text
web-security-lab/
├── .github/workflows/tests.yml
├── docs/
│   ├── architecture.md
│   ├── lab-guide.md
│   └── remediation.md
├── static/style.css
├── templates/
├── tests/test_app.py
├── app.py
├── requirements.txt
├── SECURITY.md
├── CONTRIBUTING.md
└── README.md
```

## Architecture

See [docs/architecture.md](docs/architecture.md) for the component overview and request flow.

## Responsible use and limitations

- The lab contains intentionally vulnerable code and is not suitable for production.
- The localhost guard is a safety measure, not a hardened isolation boundary.
- Do not expose the process through a proxy, tunnel, container port mapping, or port forwarding.
- Use only the included demo accounts and seeded records.
- The project demonstrates selected vulnerability classes; it is not a complete OWASP Top 10 implementation.
- Review [SECURITY.md](SECURITY.md) before using or modifying the lab.

## Contributing

Improvements to the learning experience, tests, accessibility, documentation, and safety controls are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

MIT — see [LICENSE](LICENSE).

---

**Educational project:** Build it. Understand it. Fix it. Secure it.
