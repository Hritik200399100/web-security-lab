# Security Policy

## Scope
This repository intentionally contains vulnerable code for educational use. The vulnerable routes are part of the exercise, not security defects in a production service.

## Safe-use requirements
- Run the application only on the local machine at `127.0.0.1`.
- Do not bind it to `0.0.0.0`, expose it through a tunnel, port-forward it, or deploy it to a public host.
- Use only the seeded demonstration accounts and data.
- Do not test systems you do not own or have explicit permission to assess.
- Never reuse demo passwords or the fallback secret in another application.

## Reporting an unintended issue
For a problem in the lab's safety boundary, packaging, or documentation, open a GitHub issue with safe reproduction steps. Do not include real credentials or personal data.
