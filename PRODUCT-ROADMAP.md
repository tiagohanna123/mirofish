# MiroFish — Product Roadmap

Status atual: **Engine v0.2.0** — motor de simulacao funcional e formalizado como projeto.

## Visao

MiroFish e o motor de inteligencia de enxame que permite a qualquer pessoa ou empresa simular a reacao de uma audiencia antes de publicar, lancar ou comunicar algo. Nao e um palpite — e uma simulacao com agentes multi-persona, grafos de conhecimento e LLMs.

## Fases

### Fase 1: Engine (atual — v0.x)

O que e: motor funcional, usavel por devs via API e CLI.

**Status:** Concluido (v0.2.0)
- [x] Pipeline completo: seeds → ontologia → grafo → simulacao → relatorio
- [x] 87 testes passando
- [x] CI/CD automatizado (matrix 3.11-3.13)
- [x] Zep mock local (zero dependencia externa)
- [x] Projeto formalizado (README, CONTRIBUTING, CHANGELOG, LICENSE, SECURITY, ARCHITECTURE)
- [x] DeepSeek v4 Flash suportado

**Proximos passos (engine):**
- [ ] Aumentar cobertura de testes para >50%
- [ ] Resolver erros mypy (74 pre-existentes)
- [ ] Documentacao de API (OpenAPI/Swagger)
- [ ] Exemplos prontos para cada caso de uso
- [ ] Docker compose para execucao one-command

### Fase 2: Produto (v1.0)

O que e: versao usavel por nao-devs com UI completa e onboarding.

**Pilares do produto:**
1. **Onboarding em 5 minutos** — upload de seeds + configuracao guiada
2. **Templates prontos** — perfis pre-configurados para redes sociais, produtos, eventos
3. **Visualizacoes ricas** — grafo interativo, timeline de simulacao, heatmap de sentimento
4. **Exportacao** — PDF, CSV, JSON

**Entregas:**
- [ ] UI: wizard completo de 5 etapas com feedback em tempo real
- [ ] UI: visualizacao do grafo de conhecimento interativa (force-directed graph)
- [ ] UI: timeline de simulacao com playback
- [ ] UI: dashboard de resultados (engajamento, sentimento, controversia por segmento)
- [ ] API: documentacao OpenAPI 3.0
- [ ] CLI: comando `mirofish run` para pipeline completo
- [ ] CLI: `mirofish init` para criar projeto seed
- [ ] Exemplo: "Simular reacao a post sobre novo produto"
- [ ] Exemplo: "Simular reacao a comunicado de evento"
- [ ] Exemplo: "Simular polarizacao em tema politico"

### Fase 3: SaaS (v2.0)

O que e: plataforma multi-tenant com planos, historico e colaboracao.

**Entregas:**
- [ ] Autenticacao multi-tenant
- [ ] Planos: Free (1 simulacao/mes), Pro (10), Enterprise (ilimitado)
- [ ] Historico de simulacoes por conta
- [ ] Templates colaborativos
- [ ] Webhooks para integracao com CI/CD
- [ ] Billing (Stripe/Pagarme)

### Fase 4: Plataforma (v3.0+)

O que e: marketplace de seeds e agentes, API publica para terceiros.

**Entregas:**
- [ ] Marketplace de seed packs (feito por especialistas)
- [ ] API publica com rate limiting e chaves
- [ ] SDK Python e JavaScript
- [ ] Plugin para GitHub Actions (simular antes de todo PR)
- [ ] Plugin para Zapier/Make
- [ ] Integracao com redes sociais (postar e simular reacao)

## Metricas de sucesso

| Fase | Metrica | Alvo |
|------|---------|------|
| Engine | Cobertura de testes | >50% |
| Engine | Testes passando | 100% |
| Engine | Ruff | 0 erros |
| Produto | Tempo de onboarding | <5 min |
| Produto | Simulacoes por usuario | >3 no primeiro mes |
| SaaS | MRR | R$ 5.000 no primeiro trimestre |
| SaaS | Churn | <5% mensal |
| Plataforma | Pacotes no marketplace | >10 no primeiro semestre |

## Concorrencia

| Concorrente | Foco | Diferenca do MiroFish |
|------------|------|----------------------|
| BuzzSumo | Analise de conteudo existente | MiroFish simula conteudos *nao publicados* |
| Brandwatch | Social listening | MiroFish e preditivo, nao reativo |
| Latent AI | Simulacao generica | MiroFish foca em audiencia segmentada |
| CAMEL-AI | Framework multi-agente | MiroFish e produto completo, nao framework |

## Proximos passos imediatos

1. Resolver mypy (74 erros)
2. Cobrir codigo critico com testes (ontology_generator, oasis_profile_generator)
3. Adicionar exemplos de uso no README
4. Documentar API com OpenAPI
5. Publicar Docker image
6. Coleta de feedback de 3 usuarios reais
