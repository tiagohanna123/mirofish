# MiroFish — Swarm Intelligence Engine

[![CI](https://github.com/tiagohanna123/mirofish/actions/workflows/ci.yml/badge.svg)](https://github.com/tiagohanna123/mirofish/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%20|%203.12%20|%203.13-blue)](https://www.python.org/downloads/)
[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL%203.0-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Code style: black](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

Simule reações de audiência, mapeie opinião pública e preveja engajamento antes de publicar.

MiroFish é um motor de inteligência de enxame que usa **agentes multi-agente (CAMEL-AI OASIS)**, **grafos de conhecimento** e **LLMs** para simular como diferentes segmentos de público reagem a qualquer conteúdo ou cenário.

## Casos de uso

- **Redes sociais** — teste posts antes de publicar, preveja viralização e controvérsia
- **Produtos** — simule reação de mercado a lançamentos, features ou campanhas
- **Eventos** — mapeie como diferentes audiências recebem um anúncio ou convocação
- **Politica/Opiniao** — modele polarizacao, convergencia e dissenso entre grupos

## Pipeline

```
Seeds (documentos) → Ontologia (LLM) → Grafo de conhecimento →
Criacao de agentes-persona → Simulacao multi-round (OASIS) → Relatorio PDF
```

1. **Upload de seeds** — documentos markdown/PDF descrevendo persona, audiencia, cenario
2. **Geracao de ontologia** — LLM extrai entidades, relacionamentos e segmentos
3. **Construcao do grafo** — KuzuDB/Zep armazena conhecimento estruturado
4. **Criacao de simulacao** — define parametros, plataformas (Twitter, Reddit)
5. **Preparacao de agentes** — OASIS gera perfis de personalidade para cada persona
6. **Simulacao** — agentes interagem em rounds: postam, respondem, replicam, likam
7. **Relatorio** — analise de engajamento, sentimento, controversia, segmentacao

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Backend | Python 3.11 + Flask 3.x |
| Frontend | Vue 3 + Vite |
| Simulacao | CAMEL-AI OASIS (multi-agente social) |
| Grafos | KuzuDB + Zep Cloud (com mock local) |
| LLM | OpenAI-compatible (DeepSeek v4 Flash configurado) |
| Deps Python | uv |
| Gerenciador | npm (scripts root) |
| CI/CD | GitHub Actions (matrix 3.11-3.13) |
| License | AGPL-3.0 |

## Executar localmente

### Pre-requisitos

| Ferramenta | Versao | Verificar |
|-----------|--------|----------|
| Python | >=3.11, <=3.13 | `python --version` |
| uv | Latest | `uv --version` |
| Node.js | >=18 | `node -v` |
| npm | >=9 | `npm -v` |

### Setup

```bash
cd ~/MiroFish

# Instalar dependencias (frontend + backend)
npm run setup:all

# Configurar variaveis de ambiente
cp .env.example .env
# Editar LLM_API_KEY com sua chave OpenAI-compatible

# Iniciar backend + frontend simultaneamente
npm run dev
# Backend: http://localhost:5001
# Frontend: http://localhost:3000
```

### Testes

```bash
# Backend (pytest — 87 testes: 46 smoke + 41 unit)
cd backend && source .venv/bin/activate
python -m pytest -v

# Frontend (vitest — 2 testes)
cd frontend && npm test

# Lint e formatacao (ruff)
cd backend && source .venv/bin/activate
ruff check app/ zep_mock.py tests/ scripts/
```

## Arquitetura

Ver [ARCHITECTURE.md](ARCHITECTURE.md) para documentacao detalhada da arquitetura, fluxo de dados e decisoes tecnicas.

```
MiroFish/
├── backend/                   # Flask API (:5001)
│   ├── app/
│   │   ├── api/              # Blueprints (graph, simulation, report)
│   │   ├── services/         # Core logic (ontology, graph, simulation, report)
│   │   ├── models/           # Pydantic models
│   │   └── utils/            # LLM client, file parser, logger, retry
│   ├── tests/                # Pytest suite (87 tests)
│   ├── scripts/              # Simulation runner scripts
│   ├── zep_mock.py           # Zep Cloud mock (zero external deps)
│   └── run.py                # Entry point
├── frontend/                 # Vue 3 + Vite SPA
│   ├── src/
│   │   ├── components/       # Step1-5, GraphPanel, HistoryDatabase
│   │   ├── views/            # Home, Simulation, Report, Interaction
│   │   ├── api/              # API client modules
│   │   └── __tests__/        # Vitest tests
│   └── vite.config.js
├── seeds/                    # Seed documents
│   └── tiagohanna/           # Brazilian audience simulation
├── zep_mock_data/            # Persistent mock graph storage
├── .github/workflows/        # CI/CD pipelines
├── docs/                     # Documentation
├── CHANGELOG.md              # Release history
├── CONTRIBUTING.md           # Contribution guide
├── PRODUCT-ROADMAP.md        # Product vision and strategy
└── AGENTS.md                 # Guide for AI coding agents
```

## Simulacoes pre-configuradas

### Perfil @tiagohanna

4 documentos seed em `seeds/tiagohanna/`:

| Documento | Descricao |
|-----------|-----------|
| `01-perfil-tiagohanna.md` | Persona, voice algorithm, posts reais |
| `02-audiencia-segmentos.md` | 15 agentes com padroes de reacao |
| `03-casos-virais.md` | Posts virais com analise de engajamento |
| `04-contexto-brasil-2026.md` | Contexto cultural/tech BR |

## Projetos relacionados

- [Hermes Agent Soul](https://github.com/tiagohanna123/hermes-agent-soul) — orquestrador de agentes autonomos
- [Yuzer Intelligence Engine](https://github.com/tiagohanna123/yuzer-intelligence-engine) — motor de analise de dados de bar
- [Vision Text Engine](https://github.com/tiagohanna123/vision-text-engine) — extracao de texto de imagens

## Licenca

AGPL-3.0. Ver [LICENSE](LICENSE).
