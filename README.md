# MiroFish — Swarm Intelligence Engine

Simule reações de audiência, mapeie opinião pública e preveja engajamento antes de publicar.

MiroFish é um motor de inteligência de enxame que usa agentes multi-agente (OASIS), grafos de conhecimento e LLMs para simular como diferentes segmentos de público reagem a qualquer conteúdo ou cenário.

## Casos de uso

- **Redes sociais** — teste posts antes de publicar, preveja viralização e controvérsia
- **Produtos** — simule reação de mercado a lançamentos, features ou campanhas
- **Eventos** — mapeie como diferentes audiências recebem um anúncio ou convocação
- **Política/Opinião** — modele polarização, convergência e dissenso entre grupos

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Backend | Python 3.11 + Flask 3.x |
| Frontend | Vue 3 + Vite |
| Simulação | CAMEL-AI OASIS (multi-agente social) |
| Grafos | KuzuDB + Zep Cloud (com mock local) |
| LLM | OpenAI-compatible (DeepSeek v4 Flash configurado) |
| Deps Python | uv |
| Licença | AGPL-3.0 |

## Pipeline

```
Seeds (documentos) → Ontologia (LLM) → Grafo de conhecimento → 
Criação de agentes-persona → Simulação multi-round → Relatório PDF
```

1. **Upload de seeds** — documentos markdown/PDF descrevendo persona, audiência, cenário
2. **Geração de ontologia** — LLM extrai entidades, relacionamentos e segmentos
3. **Construção do grafo** — KuzuDB/Zep armazena conhecimento estruturado
4. **Criação de simulação** — define parâmetros, plataformas (Twitter, Reddit)
5. **Preparação de agentes** — OASIS gera perfis de personalidade para cada persona
6. **Simulação** — agentes interagem em rounds: postam, respondem, replicam, likam
7. **Relatório** — análise de engajamento, sentimento, controvérsia, segmentação

## Executar localmente

```bash
cd ~/MiroFish

# Configurar dependências
npm run setup:all

# Variáveis de ambiente (criar .env na raiz)
cp .env.example .env
# Editar LLM_API_KEY com sua chave OpenAI-compatible

# Iniciar backend + frontend simultaneamente
npm run dev
# Backend: http://localhost:5001
# Frontend: http://localhost:3000
```

## Testes

```bash
# Backend (pytest, 87 testes — 46 smoke + 41 unit)
cd backend && source .venv/bin/activate && python -m pytest -v

# Frontend (vitest, 2 testes)
cd frontend && npm test
```

## Projetos relacionados

- [Hermes Agent Soul](https://github.com/tiagohanna123/hermes-agent-soul) — orquestrador de agentes autônomos
- [Yuzer Intelligence Engine](https://github.com/tiagohanna123/yuzer-intelligence-engine) — motor de análise de dados de bar
- [Vision Text Engine](https://github.com/tiagohanna123/vision-text-engine) — extração de texto de imagens
