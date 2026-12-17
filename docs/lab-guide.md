# Guided Lab

This guide is designed for a learner working against their own localhost instance.

## Before you begin
1. Start the application using the README instructions.
2. Confirm the browser address is exactly `http://127.0.0.1:5000`.
3. Sign in using a seeded demo account.
4. Keep all testing inside this local application.

## Exercises

| Area | Route | Learning objective |
|---|---|---|
| Authentication | `POST /login` | Identify unsafe SQL string construction and plaintext demo passwords. |
| Reflected input | `GET /search?q=...` | Understand why untrusted HTML must be contextually escaped. |
| Object authorization | `GET /notes/<id>` | Identify a missing object-ownership check (IDOR). |
| Secure comparison | `GET /secure-demo/<id>` | Observe server-side ownership enforcement. |
| CSRF | `POST /profile` | Identify the absence of an anti-CSRF token. |
| Session handling | Login/logout | Review cookie flags, secret management, and session lifecycle. |

## Suggested workflow
For each exercise, record the affected route and input, the trust boundary, the missing control, impact using only demo data, a remediation, and a regression test.

## Completion criteria
- Explain each vulnerability in your own words.
- Demonstrate the IDOR difference between the vulnerable and comparison routes.
- Propose a remediation for every listed weakness.
- Add or update a test that would catch a regression.

This is intentionally vulnerable educational software, not a production starter template.
