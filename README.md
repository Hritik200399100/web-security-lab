# Web Security Lab — Level 3

A deliberately vulnerable Flask app for **isolated localhost training**. Topics: SQL injection, reflected XSS, IDOR, missing CSRF protection, and session-cookie security. Includes a fixed IDOR comparison route.

## Safety
- Binds only to `127.0.0.1`; rejects non-loopback requests.
- Uses seeded demo data only.
- Never deploy, port-forward, or expose this application to a network.
- Use payloads only against this local lab.

## Run (Kali / Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Run (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py app.py
```

## Demo accounts
| User | Password |
|---|---|
| alice | alice123 |
| bob | bob123 |
| admin | admin123 |

## Lab checklist
1. Authentication: inspect the string-built SQL query and explain the injection risk.
2. Input validation: inspect `/search?q=...` and how `|safe` affects output escaping.
3. Access control: log in as Alice; compare `/notes/2` with `/secure-demo/2`.
4. CSRF: inspect the profile form and identify the missing token.
5. Session security: inspect cookie settings; discuss HttpOnly, SameSite, Secure over HTTPS, and session rotation.

## Remediation
Use parameterized SQL, password hashing, contextual output escaping, server-side authorization on every object, CSRF tokens, secure cookie flags, session rotation, rate limiting, and security tests. `/secure-demo/<id>` demonstrates an ownership check.

This is intentionally insecure educational software, not production code.


## Continuous integration
GitHub Actions runs import and local route smoke checks across Python 3.10–3.13 on pushes and pull requests.
