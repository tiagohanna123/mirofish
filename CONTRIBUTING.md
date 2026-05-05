# Contributing to MiroFish

Thank you for considering contributing to MiroFish! This document outlines the development workflow, code standards, and PR process.

## Development Environment Setup

### Prerequisites

| Tool | Version | Check |
|------|---------|-------|
| Python | ≥3.11, ≤3.12 | `python --version` |
| uv | Latest | `uv --version` |
| Node.js | ≥18 | `node -v` |
| npm | ≥9 | `npm -v` |

### Step 1: Clone and Configure

```bash
git clone <your-fork-url> ~/MiroFish
cd ~/MiroFish
cp .env.example .env
# Edit .env with your LLM_API_KEY and other settings
```

### Step 2: Install Dependencies

**One-command setup (recommended):**
```bash
npm run setup:all
```

**Or step by step:**

```bash
# Frontend dependencies
npm install && cd frontend && npm install
cd ..

# Backend dependencies (creates virtual environment automatically)
cd backend && uv sync
cd ..
```

### Step 3: Verify Setup

```bash
# Run the smoke test suite (from backend/)
cd backend
uv run pytest -v
# Expected: 46 tests passing
```

## Running Tests

All tests are located under `backend/tests/test_smoke/`.

```bash
# From backend/

# Run all tests
uv run pytest -v

# Run unit tests only (no LLM calls)
uv run pytest -v tests/test_smoke/unit/

# Run with coverage
uv run pytest -v --cov --cov-report=term

# Run specific marker
uv run pytest -v -m "not oasis"     # Skip OASIS-dependent tests
uv run pytest -v -m "slow"          # Long-running tests only
```

**Important test markers:**

| Marker | Description | Default behavior |
|--------|-------------|------------------|
| `@pytest.mark.oasis` | Requires `camel-oasis` dependency | Skipped unless `[oasis]` extra installed |
| `@pytest.mark.slow` | Tests taking >10s | Runs by default |
| `@pytest.mark.llm` | Calls real LLM endpoints | Skipped by default — mock LLM client instead |

> **Rule**: Never call real LLM endpoints in tests unless explicitly marked with `@pytest.mark.llm`. Always mock the LLM client for core logic tests.

## Linting and Type Checking

We use **ruff** for linting and formatting, and **mypy** for static type checking.

```bash
# From backend/

# Lint check
uv run ruff check .

# Auto-fix lint issues
uv run ruff check --fix .

# Format check
uv run ruff format --check .

# Auto-format
uv run ruff format .

# Type checking
uv run mypy app/
```

**Configuration** is in `backend/pyproject.toml`:

- **Line length**: 100
- **Quote style**: double
- **Ruff rulesets**: E, F, I, N, W, UP, S, B, SIM
- **Ignored rules**: `E501` (handled by formatter), `E402` (needed for Zep mock injection), `S101` (assert in tests)
- **mypy**: strict mode off, missing imports ignored, Python 3.11

## Pre-commit Hooks

We use pre-commit to automatically run ruff fix + format before each commit.

```bash
# Install hooks (run once after cloning)
uv run pre-commit install

# Run hooks manually on all files
uv run pre-commit run --all-files
```

Configuration is in `.pre-commit-config.yaml` at the project root.

## Project Structure

```
MiroFish/
├── backend/
│   ├── app/               # Flask application
│   │   ├── api/           # Blueprints (graph, simulation, report)
│   │   ├── services/      # Core logic (ontology, graph, simulation, report)
│   │   ├── models/        # Pydantic models
│   │   └── utils/         # LLM client, file parser, logger, retry
│   ├── tests/test_smoke/  # Pytest test suite
│   │   ├── unit/          # Unit tests (no LLM calls)
│   │   └── integration/   # Integration tests
│   ├── scripts/           # Simulation runner scripts
│   ├── zep_mock.py        # Zep Cloud mock (no external deps)
│   └── run.py             # Entry point
├── frontend/              # Vue 3 + Vite SPA
├── seeds/                 # Seed documents for simulations
│   └── tiagohanna/        # Brazilian audience simulation seeds
└── zep_mock_data/         # Persistent Zep mock graph storage
```

## Architecture Notes

- **Zep Mock Injection**: `app/__init__.py` injects `zep_mock` into `sys.modules['zep_cloud']` before any other imports. This replaces Zep Cloud entirely — no internet access required for graph operations.
- **DeepSeek v4 Flash**: A thinking model whose reasoning tokens consume the `max_tokens` budget. When using it, set `max_tokens=16384` in `ontology_generator.py`.
- **OASIS in tests**: The `camel-oasis` package has heavy dependencies. Tests that depend on it use `@pytest.mark.oasis` and are skipped when the dependency is not installed. Always mock the OASIS layer for core logic tests.
- **Chinese Comments**: The original upstream codebase uses Chinese comments throughout. Do not translate them unless the task explicitly requires it.

## Pull Request Process

1. **Fork the repository** and create a feature branch from `main`:
   ```bash
   git checkout -b feat/your-feature-name
   ```

2. **Make your changes**, keeping them focused on a single concern.

3. **Run the full test suite** and ensure all tests pass:
   ```bash
   cd backend && uv run pytest -v
   ```

4. **Run linting and formatting**:
   ```bash
   uv run ruff check .
   uv run ruff format --check .
   uv run mypy app/
   ```

5. **Write or update tests** for your changes:
   - Place unit tests in `backend/tests/test_smoke/unit/`
   - Place integration tests in `backend/tests/test_smoke/integration/`
   - Add shared fixtures to `backend/tests/test_smoke/conftest.py`

6. **Commit your changes** with a clear, descriptive message:
   ```bash
   git commit -m "feat: add X capability"
   ```

7. **Push to your fork** and open a Pull Request against the `main` branch.

8. **In the PR description**, include:
   - What the change does
   - Why it's needed
   - How it was tested
   - Any breaking changes or migration steps

## Code Style Guidelines

- **Python**: Follow PEP 8 via ruff formatter. Use type hints for all function signatures.
- **Imports**: Sort using ruff's import ordering (I ruleset).
- **Tests**: Use pytest fixtures from `conftest/` directory. Mock external services.
- **Error handling**: Use explicit exception types. Avoid bare `except:`.
- **Logging**: Use the project's structured logger (`app.utils.logger`), not `print()`.

## Adding Dependencies

```bash
# Backend (from backend/)
uv add <package-name>     # Production dependency
uv add --dev <package>   # Development dependency

# Frontend (from frontend/)
npm install <package>
```

## License

By contributing, you agree that your contributions will be licensed under the AGPL-3.0 License.

## Questions?

Open an issue or reach out via the project's Discord / community channels listed in the README.
