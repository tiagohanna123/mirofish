# MiroFish — Guia para Agentes de IA

## Estrutura do projeto

```
MiroFish/
├── backend/                    # Flask API (:5001)
│   ├── app/
│   │   ├── __init__.py         # App factory + Zep mock injection
│   │   ├── config.py           # Config (.env na raiz)
│   │   ├── api/                # Blueprints: graph, simulation, report
│   │   ├── models/             # Project, Task
│   │   ├── services/           # Ontology, graph, simulation, report
│   │   └── utils/              # LLM client, logger, file parser, locale
│   ├── tests/test_smoke/       # 46 testes de integração (pytest)
│   ├── zep_mock.py             # Mock local para Zep Cloud
│   └── pyproject.toml          # Deps + ruff + mypy + pytest config
├── frontend/                   # Vue 3 + Vite (:3000)
│   ├── src/
│   │   ├── components/         # Step1-5, GraphPanel, HistoryDatabase
│   │   ├── views/              # Home, Simulation, Report, Interaction
│   │   ├── api/                # graph.js, simulation.js, report.js
│   │   └── __tests__/          # Vitest tests
│   └── vitest.config.js
├── seeds/tiagohanna/           # Documentos de entrada
├── zep_mock_data/              # Dados mockados do Zep
├── .github/workflows/
│   ├── ci.yml                  # Lint + test + build
│   └── docker-image.yml        # Docker build (tag push)
└── package.json                # Scripts raiz (npm run dev, backend, frontend)
```

## Como rodar

```bash
# Setup
npm run setup:all              # Instala deps frontend + backend
cd backend && uv sync --group dev  # Instala deps dev (pytest, ruff, mypy)

# Dev
npm run dev                    # Backend :5001 + Frontend :3000
```

## Como testar

```bash
# Backend
cd backend && source .venv/bin/activate && python -m pytest tests/test_smoke/ -v

# Frontend
cd frontend && npm test
```

## Lint

```bash
cd backend && source .venv/bin/activate && ruff check app/ zep_mock.py
```

## Convenções

- **Backend:** Flask 3.x, blueprints, injecao de mock Zep via `sys.modules`
- **Frontend:** Vue 3 Options API, Vue Router, i18n
- **LLM:** OpenAI-compatible via `utils/llm_client.py`
- **DeepSeek v4 Flash:** `max_tokens=16384` (raciocinio consome tokens)
- **Zep:** Desabilitado localmente — mock em `zep_mock.py`
- **Comentários:** Original em chinês, nossos patches em português
- **pyproject.toml:** Em `backend/pyproject.toml`, não na raiz

## Pipeline principal

1. Upload seeds → `POST /api/graph/ontology/generate` (LLM gera ontologia)
2. Build graph → `POST /api/graph/build` (KuzuDB/Zep mock)
3. Create sim → `POST /api/simulation/create`
4. Prepare agents → `POST /api/simulation/prepare` (~90s para 15 agentes)
5. Run sim → `POST /api/simulation/start` (multi-round)
6. Report → `POST /api/report/generate` (usar script custom `/tmp/gen_pdf_v4.py`)
