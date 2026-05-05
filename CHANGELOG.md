# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] — 2026-05-05

### Added

- **Project formalization complete** — all open-source project artifacts:
  - `ARCHITECTURE.md` — detailed architecture documentation with layer structure, data flow diagrams, and technical decisions
  - `SECURITY.md` — vulnerability reporting policy and supported versions
  - `CODE_OF_CONDUCT.md` — Contributor Covenant v2.0
  - `PRODUCT-ROADMAP.md` — 4-phase product strategy (Engine → Product → SaaS → Platform)
  - `.github/dependabot.yml` — automated dependency updates (pip, npm, GitHub Actions)
  - `docs/` — documentation directory structure
- **README.md expanded** — added project badges (CI, Python versions, license, Ruff), pre-requisites table, architecture overview, seed document index, and related projects section

### Changed

- **pyproject.toml** — version bumped to 0.3.0

### Fixed

- _None — no code changes in this release, only documentation and project structure._

## [0.2.0] — 2026-05-05

This is a maintained fork of [666ghj/MiroFish](https://github.com/666ghj/MiroFish) with significant enhancements.

### Added

- **Zep Cloud mock** (`backend/zep_mock.py`) — fully local Zep graph storage replacement with no external dependencies; injected into `sys.modules['zep_cloud']` at import time
- **Seed documents** (`seeds/tiagohanna/`) — 4 seed documents for Brazilian audience simulation scenarios
- **Automated simulation runner scripts** (`backend/scripts/`) — `run_parallel_simulation.py`, `run_twitter_simulation.py`, `run_reddit_simulation.py`, `action_logger.py`, `test_profile_format.py`
- **Smoke test suite** — 46 tests covering core services (ontology generation, graph building, simulation management, report agent, Zep tools, health checks)

### Changed

- **DeepSeek v4 Flash patches** — `ontology_generator.py` uses `max_tokens=16384` to accommodate reasoning token budget of thinking models
- **Configuration** — `OASIS_SIMULATION_DATA_DIR` restructured, report agent tool-call and reflection round limits configurable via environment variables
- **Python package management** — migrated to `uv` with modern `pyproject.toml` configuration (ruff, mypy, pytest, coverage)
- **Test structure** — tests organized under `tests/test_smoke/` with unit and integration subdirectories; OASIS-dependent tests marked `@pytest.mark.oasis` and `@pytest.mark.slow`
- **Frontend** — Vue 3 + Vite SPA

### Fixed

- Reasoning token overflow in ontology generation when using DeepSeek v4 Flash

## [0.1.0] — 2025 (original fork)

### Added

- Base fork from [666ghj/MiroFish](https://github.com/666ghj/MiroFish)
- Original swarm intelligence engine: seed document ingestion, knowledge graph construction, multi-agent OASIS simulations, and report generation
- Flask backend with graph, simulation, and report API blueprints
- KuzuDB + Zep Cloud integration
- CAMEL-AI OASIS simulation engine integration
- OpenAI-compatible LLM client
- Docker deployment support
- Chinese and English documentation
