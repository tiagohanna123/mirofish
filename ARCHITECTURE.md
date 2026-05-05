# MiroFish Architecture

## Visao geral

MiroFish e um motor de inteligencia de enxame que simula reacoes de audiencia usando multi-agentes, grafos de conhecimento e LLMs. A arquitetura segue um pipeline de 7 etapas, do upload de documentos a geracao de relatorio.

```
┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
│  Seeds   │ → │Ontologia │ → │  Grafo   │ → │Simulacao │ → │ Preparo  │ → │ Rodada   │ → │Relatorio │
│(upload)  │   │(LLM)     │   │(Kuzu/Zep)│   │(param)   │   │(OASIS)   │   │(multi)   │   │(PDF)     │
└──────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘
```

## Camadas

### 1. Backend (Flask 3.x)

```
backend/
├── app/
│   ├── __init__.py          # App factory + Zep mock injection
│   ├── config.py            # Config (.env na raiz, multi-ambiente)
│   ├── api/                 # Blueprints REST
│   │   ├── graph.py         # Ontologia e construcao de grafo
│   │   ├── simulation.py    # Criacao, preparo e execucao de simulacao
│   │   └── report.py        # Geracao de relatorio PDF
│   ├── models/              # Pydantic models
│   │   ├── project.py       # Projeto (seeds, ontology, status)
│   │   └── task.py          # Tarefa (progresso, mensagens)
│   ├── services/            # Logica central
│   │   ├── ontology_generator.py    # LLM → ontologia
│   │   ├── graph_builder.py         # Ontologia → grafo Kuzu/Zep
│   │   ├── simulation_config_generator.py  # Parametros de simulacao
│   │   ├── oasis_profile_generator.py       # OASIS profile generation
│   │   ├── simulation_manager.py   # Gerenciamento de estado
│   │   ├── simulation_runner.py    # Execucao multi-round
│   │   ├── simulation_ipc.py       # Comunicacao entre processos
│   │   ├── report_agent.py         # Sintese de relatorio
│   │   ├── text_processor.py       # Processamento de texto
│   │   ├── zep_entity_reader.py    # Leitura de entidades do grafo
│   │   ├── zep_graph_memory_updater.py  # Atualizacao de memoria
│   │   └── zep_tools.py            # Ferramentas de grafo
│   └── utils/               # Utilitarios
│       ├── llm_client.py    # Cliente LLM OpenAI-compatible
│       ├── file_parser.py   # Parse de markdown/PDF
│       ├── logger.py        # Logger estruturado
│       ├── locale.py        # Localizacao
│       ├── retry.py         # Retry com backoff
│       └── zep_paging.py    # Paginacao de entidades
├── tests/                   # Suite de testes
├── scripts/                 # Scripts de simulacao standalone
├── zep_mock.py              # Mock completo do Zep Cloud
└── run.py                   # Entry point
```

### 2. Frontend (Vue 3 + Vite)

```
frontend/
├── src/
│   ├── components/
│   │   ├── Step1.vue - Step5.vue    # Pipeline steps
│   │   ├── GraphPanel.vue           # Visualizacao do grafo
│   │   ├── HistoryDatabase.vue      # Historico de simulacoes
│   │   └── ...                      # UI components
│   ├── views/
│   │   ├── HomeView.vue             # Pagina inicial (pipeline)
│   │   ├── SimulationView.vue       # Visualizacao de simulacao
│   │   ├── ReportView.vue           # Relatorio
│   │   └── InteractionView.vue      # Interacao com agentes
│   └── api/
│       ├── graph.js                 # API client para graph endpoints
│       ├── simulation.js            # API client para simulacao
│       └── report.js                # API client para relatorio
├── vite.config.js
└── vitest.config.js
```

## Fluxo de dados detalhado

### Pipeline de simulacao

```
POST /api/graph/ontology/generate
  ├── seeds (multipart: arquivos markdown/PDF)
  ├── LLM extrai entidades e relacionamentos
  └── retorna ontologia JSON

POST /api/graph/build
  ├── ontologia JSON
  ├── KuzuDB/Zep mock armazena nos e arestas
  └── retorna graph_id

POST /api/simulation/create
  ├── graph_id, platform, rounds, agent_count
  └── retorna simulation_id

POST /api/simulation/prepare
  ├── OASIS gera perfis de personalidade (~90s p/ 15 agentes)
  └── retorna status

POST /api/simulation/start
  ├── multi-round: agentes postam, respondem, replicam
  └── streaming de eventos em tempo real

POST /api/report/generate
  ├── analise de engajamento, sentimento, controversia
  └── relatorio PDF
```

### Zep Mock

A camada Zep Cloud e completamente mockada localmente via `zep_mock.py`. A injecao ocorre em `app/__init__.py`:

```python
import sys
import zep_mock
sys.modules['zep_cloud'] = zep_mock
```

Isso permite:
- Operacoes de grafo sem dependencia externa
- Dados persistentes em `zep_mock_data/{graph_id}.json`
- Testes sem conexao com internet

## Decisoes tecnicas

| Decisao | Alternativa | Motivo |
|---------|------------|--------|
| Flask (nao FastAPI) | FastAPI | Codigo upstream usa Flask; migracao quebraria compatibilidade |
| Vue 3 Options API | Composition API | Codigo upstream existente; consistencia |
| uv (nao pip/poetry) | pip, poetry | Velocidade de resolucao de dependencias |
| Zep mock local | Zep Cloud real | Zero dependencia externa para dev/test |
| pyproject.toml no backend | pyproject.toml na raiz | Repo temecossistema Python + JS; evitar conflito |
| Ruff (nao black/flake8) | black, flake8, isort | Unificado, mais rapido, zero config |

## Qualidade

- **87 testes:** 46 smoke + 41 unit
- **Cobertura:** ~24% (inicial, focando em logica critica)
- **Ruff:** 0 erros, 47 arquivos formatados
- **Mypy:** configurado (74 erros pre-existentes do upstream, CI nao bloqueia)
- **CI/CD:** Matrix Python 3.11-3.13, lint + test + coverage + build
- **Pre-commit:** ruff fix + format + trailing-whitespace + end-of-file

## DeepSeek v4 Flash

O modelo DeepSeek v4 Flash e um modelo de raciocinio — tokens de reasoning consomem `max_tokens`. Configuracao necessaria em `ontology_generator.py`:

```python
result = self.llm_client.chat_json(messages=messages, max_tokens=16384)
```

## Dependencias

### Backend (producao)

```
flask, flask-cors, openai, PyMuPDF, charset-normalizer,
chardet, python-dotenv, pydantic
```

### Backend (opcional)

```
camel-oasis==0.2.5, camel-ai==0.2.78   # [oasis]
zep-cloud==3.13.0                        # [zep]
```

### Backend (dev)

```
pytest, pytest-cov, pytest-mock, ruff, mypy, pre-commit
```
