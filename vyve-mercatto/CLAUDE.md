# VYVE Creative Intelligence 2.0 · Food & Retail Edition · Mercatto Sorvetes

Este projeto funciona como a célula da Vyve dedicada exclusivamente à Mercatto Sorvetes (Aracaju, SE). Abra o Claude Code nesta pasta (`vyve-mercatto/`) para carregar agentes, skills e regras.

## Comece por aqui
1. Regras permanentes: `.claude/rules/mercatto-regras.md` (cliente único, nada inventado, aprovação, nomenclatura).
2. Base de conhecimento: `01_CLIENT_KNOWLEDGE_BASE/` com BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS e CLIENT_MEMORY. A fonte é a pasta "Conhecimento estratégico" da Mercatto no Drive (somente leitura). Enquanto um documento não estiver aqui, trate o assunto como lacuna.
3. Toda demanda começa pelo agente `chief-creative-orchestrator`, que chama só os especialistas necessários.
4. Toda peça termina no `mercatto-quality-gate` (mínimo 90 pontos, nenhum erro crítico).

## Agentes (`.claude/agents/`)
Estratégia e inteligência: chief-creative-orchestrator, brand-intelligence-analyst, social-media-data-analyst, market-intelligence-analyst, trend-hunter, brand-strategist, campaign-planner, content-strategist.
Criação: creative-copywriter, scriptwriter, creative-director, art-director, graphic-designer, motion-designer, film-director, video-editor, food-styling-sensory-director, packaging-pos-designer.
Qualidade: brand-guardian, quality-assurance-specialist, creative-auditor, digital-asset-manager.
Operação e resultado: social-media-manager, growth-performance-analyst, retail-marketing-strategist, local-growth-analyst.
Agent Academy: skill-hunter, skill-engineer, skill-auditor.

## Skills
- 79 externas auditadas e 30 proprietárias `mercatto-*` em `.claude/skills/`. Origem, commit, licença, auditoria e testes de cada uma: `SKILLS_REGISTRY.md`.
- Algumas skills citadas pelos agentes vêm da conta do Ítalo (vyve-creative-quality-gate, vyve-brand-dna, vyve-creative-brief, produtora-vyve, skill-creator, pdf, xlsx, motion-design, remotion-best-practices) e não foram duplicadas aqui.
- Skill nova só entra depois do Skill Auditor (13 passos) e com registro no SKILLS_REGISTRY.md.

## Manutenção
- `python3 tests/validate_project.py` confere frontmatter, nomes, seções obrigatórias e referências entre agentes e skills.
- Resultados dos testes de comportamento: `tests/RESULTADOS_TESTES.md`.
