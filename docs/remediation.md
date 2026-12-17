# Remediation Reference

The application is intentionally insecure. This page describes production-grade directions; it does not convert the training routes into a production service.

| Finding | Training weakness | Recommended control |
|---|---|---|
| SQL injection | Login query interpolates user input. | Use parameterized SQL exclusively. |
| Weak credential storage | Demo passwords are plaintext. | Hash passwords with scrypt, Argon2id, or bcrypt. |
| Reflected XSS | Search output is explicitly marked safe. | Keep template auto-escaping enabled; encode output for its context. |
| IDOR | Note lookup omits owner authorization. | Enforce authorization on every object request. |
| CSRF | Profile POST has no anti-CSRF token. | Use framework-supported CSRF protection. |
| Session security | HttpOnly is disabled and a fallback secret exists. | Use a strong external secret; enable HttpOnly, Secure over HTTPS, SameSite, and rotate sessions. |
| Abuse resistance | No login throttling is implemented. | Add rate limiting, monitoring, and account protections. |

## Secure development checklist
- [ ] Parameterized database access
- [ ] Strong password hashing
- [ ] Context-aware output encoding
- [ ] Server-side object authorization
- [ ] CSRF protection on state-changing requests
- [ ] Secure cookie configuration and secret management
- [ ] Rate limiting and security logging
- [ ] Automated security regression tests
