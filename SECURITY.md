# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in MiroFish, please report it privately.

**Do not open a public issue.** Instead, send an email to **tiagohanna@gmail.com** with:

- A description of the vulnerability
- Steps to reproduce (if applicable)
- Potential impact
- Any suggested fix (optional)

You should receive a response within 48 hours. If you do not, please follow up.

## Scope

This security policy covers:

- The MiroFish backend (`backend/`) — Flask API, LLM client, file parser
- The MiroFish frontend (`frontend/`) — Vue 3 SPA
- CI/CD pipelines (`.github/workflows/`)
- Build and deployment scripts

Not covered:

- Third-party dependencies (report to their respective maintainers)
- LLM providers (OpenAI, DeepSeek — report to their security teams)
- Zep Cloud (report to Zep)

## Security practices

- **API keys**: stored in `.env` file (gitignored). Never commit secrets.
- **LLM calls**: API key is passed via environment variable, never hardcoded.
- **File uploads**: markdown/PDF parsed with PyMuPDF; no arbitrary code execution.
- **Mock layer**: Zep Cloud is mocked locally (`zep_mock.py`) — no external graph service.
- **Dependencies**: managed via `uv.lock` and `package-lock.json` (pinned transitive deps).
- **CI/CD**: lint (ruff) runs on every push/PR to catch code quality issues.

## Supported versions

| Version | Supported |
|---------|-----------|
| >= 0.2.0 | Yes |
| < 0.2.0 | No |
