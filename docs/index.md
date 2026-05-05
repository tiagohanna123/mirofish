# MiroFish Documentation

Bem-vindo a documentacao do MiroFish — Swarm Intelligence Engine.

## Indice

- [README](../README.md) — visao geral, setup, uso basico
- [ARCHITECTURE](../ARCHITECTURE.md) — arquitetura detalhada, fluxo de dados, decisoes tecnicas
- [CONTRIBUTING](../CONTRIBUTING.md) — guia de contribuicao, desenvolvimento, PRs
- [SECURITY](../SECURITY.md) — politica de seguranca
- [CODE_OF_CONDUCT](../CODE_OF_CONDUCT.md) — codigo de conduta
- [PRODUCT-ROADMAP](../PRODUCT-ROADMAP.md) — roadmap de produto e estrategia
- [AGENTS](../AGENTS.md) — guia para agentes de IA no projeto

## Comandos uteis

```bash
# Setup completo
npm run setup:all

# Desenvolvimento (backend :5001 + frontend :3000)
npm run dev

# Testes backend
cd backend && source .venv/bin/activate && python -m pytest -v

# Testes frontend
cd frontend && npm test

# Lint
cd backend && source .venv/bin/activate && ruff check app/ zep_mock.py tests/ scripts/

# Build frontend
cd frontend && npm run build
```

## Seeds pre-configurados

- `seeds/tiagohanna/` — simulacao de audiencia brasileira para o perfil @tiagohanna (4 documentos)
