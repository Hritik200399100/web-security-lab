# Contributing

Contributions that improve educational value, safety, tests, accessibility, or documentation are welcome.

## Development setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
```

## Guidelines
- Keep the application restricted to localhost.
- Do not add real credentials, external targets, public deployment instructions, or unsafe defaults.
- Label intentionally vulnerable code and document remediation.
- Add regression tests for behavior changes.
- Keep instructions reproducible across supported Python versions.

## Pull requests
Describe the educational objective, summarize the change, list tests run, and note safety implications.
