# SKILLS_REGISTRY: Moving Health / VYVE Creative Intelligence 2.0

Registro gerado na auditoria de 2026-12-07/08. Ambiente: **Claude Code** (na web, sessão em nuvem). Instalação **no escopo do projeto** (`movinghealth-workspace/.claude/skills/`), nunca global. Cada skill instalada traz `UPSTREAM.md` com repositório, commit auditado e licença.

## Resumo

| Situação | Quantidade |
|---|---|
| Repositórios externos localizados e clonados (commit fixado) | 13 de 13 |
| Skills selecionadas e auditadas | 109 |
| Instaladas por completo | 98 |
| Instaladas parcialmente (scripts de rede ou upload removidos) | 3 |
| Não duplicadas (já disponíveis na conta) | 6 |
| Não instaladas | 2 |
| Com teste funcional executado e aprovado | 12 |
| Propostas proprietárias movinghealth-* (rascunho, não ativas) | 40 |
| Definições de agente (`.claude/agents/`) | 34 |

**Como foi instalado.** Os arquivos auditados foram copiados dos clones no commit indicado. O CLI `npx skills add` não foi executado porque ele próprio é código externo não auditado e baixaria a versão mais recente, não a auditada. O resultado é o mesmo layout que o CLI gera para Claude Code (`.claude/skills/<nome>/SKILL.md`).

**Sobre "funcionando".** Skills só de instruções (a maioria) foram validadas na estrutura (frontmatter, nome igual à pasta, descrição) e na leitura do conteúdo. Isso não prova o comportamento em uma conversa real. O teste de carregamento pelo Claude Code não pôde ser rodado aqui (o Claude Code não está autenticado no contêiner) e está nas pendências. Skills com scripts foram executadas com dados fictícios; os resultados estão na coluna Teste.

## Procedimento de auditoria aplicado (14 passos)

1. Disponibilidade prévia verificada (conta já tem `skill-creator`, `pdf`, `docx`, `pptx`, `xlsx` e `remotion-best-practices`: não duplicadas).
2. Procedência: clone direto do repositório original citado no briefing.
3. README e SKILL.md lidos; frontmatter validado.
4. Commit fixado (coluna Commit).
5. Licença verificada (MIT, Apache-2.0; `doc-coauthoring` sem licença foi recusada).
6. Scripts inspecionados por varredura estática (rede, credenciais, execução de processos, comandos destrutivos, ofuscação, injeção de instruções, publicação automática) e leitura manual dos casos marcados. Script: `audit/audit.py`; resultado bruto: `audit/audit.json`.
7. Dependências registradas.
8. Riscos de segurança registrados; relatório de segurança do próprio upstream da K-Dense consultado.
9. Pedidos de credenciais identificados (Groq, OpenAI, OpenRouter): rotas desligadas por regra.
10. Testes com dados fictícios (`tests/`).
11. Só recursos aprovados instalados.
12. Associação a agentes (coluna Agentes).
13. Teste funcional (coluna Teste).
14. Resultados registrados aqui.

## Repositórios

| # | Repositório | Commit | Licença | Data do commit |
|---|---|---|---|---|
| 1 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `b985a4d730` | MIT | 2026-12-06 |
| 2 | [social-media-skills/skills](https://github.com/social-media-skills/skills) | `f28cef2b70` | MIT | 2026-10-15 |
| 3 | [social-media-skills/instagram-reel-to-script](https://github.com/social-media-skills/instagram-reel-to-script) | `c03319059e` | MIT | 2026-10-15 |
| 4 | [social-media-skills/video-to-shorts-skill](https://github.com/social-media-skills/video-to-shorts-skill) | `2e20fb008b` | MIT | 2026-11-11 |
| 5 | [zstvns/design-skills](https://github.com/zstvns/design-skills) | `d612aa928d` | MIT | 2026-11-25 |
| 6 | [anthropics/skills](https://github.com/anthropics/skills) | `c82f95bc9d` | Apache-2.0 por skill (doc-coauthoring sem licença) | 2026-12-04 |
| 7 | [remotion-dev/skills](https://github.com/remotion-dev/skills) | `95b307d6c8` | ver repositório (idêntico ao fork itovieira84-lang/skills) | 2026-12-07 |
| 8 | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills) | `46b6dc3e4f` | MIT | 2026-12-07 |
| 9 | [Gang-of-Beads/video-understanding-skill](https://github.com/Gang-of-Beads/video-understanding-skill) | `5430cfbb6d` | MIT | 2026-09-01 |
| 10 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | `06ce43d059` | MIT | 2026-12-07 |
| 11 | [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer) | `9820740d25` | MIT | 2026-11-07 |
| 12 | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills) | `9449d363e1` | MIT | 2026-09-25 |
| 13 | [vercel-labs/skills](https://github.com/vercel-labs/skills) | `fc1cc73bce` | MIT | 2026-12-07 |

## Skills

Legenda de auditoria: **limpa** = só Markdown, sem scripts; **scripts locais** = scripts revisados que rodam só na máquina; detalhes de achados nas notas.

| Skill | Repositório | Status | Auditoria | Agentes | Teste | Pendências |
|---|---|---|---|---|---|---|
| `marketing-plan` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa (menciona APIs só em texto) | campaign-planner, chief-creative-orchestrator | Só estrutura (skill de instruções) | — |
| `product-marketing` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | brand-intelligence-analyst, brand-strategist, healthcare-business-strategist | Só estrutura (skill de instruções) | — |
| `marketing-psychology` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | brand-strategist, healthcare-business-strategist | Só estrutura (skill de instruções) | — |
| `customer-research` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | brand-intelligence-analyst, executive-education-strategist, market-intelligence-analyst | Só estrutura (skill de instruções) | — |
| `competitor-profiling` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | market-intelligence-analyst | Só estrutura (skill de instruções) | — |
| `marketing-ideas` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | market-intelligence-analyst | Só estrutura (skill de instruções) | — |
| `marketing-council` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | chief-creative-orchestrator | Só estrutura (skill de instruções) | — |
| `community-marketing` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | medical-community-strategist | Só estrutura (skill de instruções) | — |
| `onboarding` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | executive-education-strategist, medical-community-strategist | Só estrutura (skill de instruções) | — |
| `churn-prevention` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | fellowship-growth-strategist, medical-community-strategist | Só estrutura (skill de instruções) | — |
| `referrals` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | fellowship-growth-strategist, medical-community-strategist | Só estrutura (skill de instruções) | — |
| `marketing-loops` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | campaign-planner, fellowship-growth-strategist | Só estrutura (skill de instruções) | — |
| `events` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | campaign-planner, event-experience-director | Só estrutura (skill de instruções) | — |
| `launch` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | campaign-planner, event-experience-director, fellowship-growth-strategist | Só estrutura (skill de instruções) | — |
| `co-marketing` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | campaign-planner, event-experience-director | Só estrutura (skill de instruções) | — |
| `public-relations` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa (menciona APIs só em texto) | event-experience-director | Só estrutura (skill de instruções) | — |
| `offers` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | healthcare-business-strategist, high-ticket-sales-strategist | Só estrutura (skill de instruções) | — |
| `pricing` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | healthcare-business-strategist, high-ticket-sales-strategist | Só estrutura (skill de instruções) | — |
| `sales-enablement` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | high-ticket-sales-strategist | Só estrutura (skill de instruções) | — |
| `lead-magnets` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | campaign-planner, fellowship-growth-strategist | Só estrutura (skill de instruções) | — |
| `revops` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | high-ticket-sales-strategist | Só estrutura (skill de instruções) | — |
| `emails` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | creative-copywriter, high-ticket-sales-strategist | Só estrutura (skill de instruções) | — |
| `copywriting` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | creative-copywriter | Só estrutura (skill de instruções) | — |
| `copy-editing` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | creative-copywriter, quality-assurance-specialist | Só estrutura (skill de instruções) | — |
| `content-strategy` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | content-strategist | Só estrutura (skill de instruções) | — |
| `ad-creative` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa (menciona APIs só em texto) | — | Só estrutura (skill de instruções) | — |
| `social` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa (menciona APIs só em texto) | social-media-manager | Só estrutura (skill de instruções) | — |
| `video` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa (menciona APIs só em texto) | film-director | Só estrutura (skill de instruções) | — |
| `analytics` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | growth-performance-analyst | Só estrutura (skill de instruções) | — |
| `attribution` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa (menciona APIs só em texto) | growth-performance-analyst | Só estrutura (skill de instruções) | — |
| `conversion-tracking` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | scripts locais | growth-performance-analyst | Autoteste do upstream: 26 receitas conferem com os snippets | — |
| `ab-testing` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/b985a4d730746020a35e0cc5b40b41ce09b296d4) | Instalada | limpa | growth-performance-analyst | Só estrutura (skill de instruções) | — |
| `brand-profile` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | brand-intelligence-analyst | Só estrutura (skill de instruções) | — |
| `voice-builder` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | brand-guardian, brand-strategist | Só estrutura (skill de instruções) | — |
| `audience-research` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | brand-intelligence-analyst | Só estrutura (skill de instruções) | — |
| `social-strategy` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | content-strategist, social-media-manager | Só estrutura (skill de instruções) | — |
| `content-calendar` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | content-strategist | Só estrutura (skill de instruções) | — |
| `content-pillars` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | content-strategist | Só estrutura (skill de instruções) | — |
| `hook-writer` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | creative-copywriter, trend-hunter | Só estrutura (skill de instruções) | — |
| `caption-writer` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | creative-copywriter, social-media-manager | Só estrutura (skill de instruções) | — |
| `short-form-video-script` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | scriptwriter | Só estrutura (skill de instruções) | — |
| `reels-script` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | scriptwriter | Só estrutura (skill de instruções) | — |
| `carousel-writer` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | creative-copywriter | Só estrutura (skill de instruções) | — |
| `story-writer` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | creative-copywriter | Só estrutura (skill de instruções) | — |
| `storytelling-and-narrative` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | scriptwriter, trend-hunter | Só estrutura (skill de instruções) | — |
| `educational-content-and-how-to` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | content-strategist, executive-education-strategist | Só estrutura (skill de instruções) | — |
| `linkedin-post-writer` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | creative-copywriter | Só estrutura (skill de instruções) | — |
| `linkedin-growth` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | social-media-data-analyst | Só estrutura (skill de instruções) | — |
| `instagram-seo` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | social-media-manager | Só estrutura (skill de instruções) | — |
| `instagram-growth` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | social-media-data-analyst | Só estrutura (skill de instruções) | — |
| `social-proof-and-testimonials` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | high-ticket-sales-strategist | Só estrutura (skill de instruções) | — |
| `community-management` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | medical-community-strategist, social-media-manager | Só estrutura (skill de instruções) | — |
| `analytics-and-reporting` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | creative-auditor, social-media-data-analyst | Só estrutura (skill de instruções) | — |
| `profile-optimization` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | social-media-data-analyst, social-media-manager | Só estrutura (skill de instruções) | — |
| `content-recycling` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | content-strategist, social-media-data-analyst | Só estrutura (skill de instruções) | — |
| `behind-the-scenes-and-founder` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | event-experience-director | Só estrutura (skill de instruções) | — |
| `podcast-and-audiograms` | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) | Instalada | limpa | event-experience-director | Só estrutura (skill de instruções) | — |
| `instagram-reel-to-script` | [social-media-skills/instagram-reel-to-script](https://github.com/social-media-skills/instagram-reel-to-script/tree/c03319059e76a250f15115a46796a83dee5f9255) | Instalada | scripts locais; yt-dlp só se receber URL | scriptwriter, trend-hunter | Vídeo sintético local: análise de cenas gerada (sem URL, sem transcrição) | — |
| `video-to-shorts-skill` | [social-media-skills/video-to-shorts-skill](https://github.com/social-media-skills/video-to-shorts-skill/tree/2e20fb008b584f3927798f36f580401d75318600) | Instalada parcial | upload automático removido; rotas Groq/OpenAI desligadas por regra | video-editor | Legenda fictícia em modo local (--from) + corte vertical 1080x1920 renderizado | — |
| `creative-direction` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa | creative-auditor, creative-director | Só estrutura (skill de instruções) | — |
| `design-principles` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa | brand-guardian, creative-director, graphic-designer | Só estrutura (skill de instruções) | — |
| `brand` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa (menciona APIs só em texto) | brand-guardian, brand-strategist | Só estrutura (skill de instruções) | — |
| `brand-strategy` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa | brand-strategist | Só estrutura (skill de instruções) | — |
| `art-direction` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa | art-director, creative-director | Só estrutura (skill de instruções) | — |
| `design-system` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | scripts locais | art-director | Só estrutura (skill de instruções) | — |
| `design-motion-design` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa | motion-designer | Só estrutura (skill de instruções) | Renomeada para `design-motion-design` (conflito com `motion-design` da conta). |
| `product-film` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa | film-director | Só estrutura (skill de instruções) | — |
| `collateral-design` | [zstvns/design-skills](https://github.com/zstvns/design-skills/tree/d612aa928d7e254da4b5970f4a33040d2e3640c6) | Instalada | limpa (menciona APIs só em texto) | art-director, graphic-designer | Só estrutura (skill de instruções) | — |
| `skill-creator` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Não duplicada | — | skill-engineer | — | Já disponível: anthropic-skills:skill-creator |
| `canvas-design` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Instalada | limpa | art-director, graphic-designer | Só estrutura (skill de instruções) | — |
| `doc-coauthoring` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Não instalada | limpa | — | — | Sem arquivo de licença no upstream (nem na pasta da skill nem na raiz do repositório). Não redistribuída até haver licença explícita. |
| `internal-comms` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Instalada | limpa | chief-creative-orchestrator, digital-asset-manager | Só estrutura (skill de instruções) | — |
| `pdf` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Não duplicada | — | — | — | Já disponível: anthropic-skills:pdf |
| `docx` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Não duplicada | — | — | — | Já disponível: anthropic-skills:docx |
| `pptx` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Não duplicada | — | — | — | Já disponível: anthropic-skills:pptx |
| `xlsx` | [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | Não duplicada | — | — | — | Já disponível: anthropic-skills:xlsx |
| `remotion-best-practices` | [remotion-dev/skills](https://github.com/remotion-dev/skills/tree/95b307d6c8b2de01548b5c8f8a1e396c18c83bbd) | Não duplicada | — | motion-designer | — | Já disponível: remotion-best-practices (mesmo commit 95b307d do fork itovieira84-lang/skills) |
| `video-editing-router` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | limpa | video-editor | Só estrutura (skill de instruções) | — |
| `ffmpeg-essentials` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | limpa | video-editor | Só estrutura (skill de instruções) | — |
| `captions-subtitles` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | limpa | motion-designer, video-editor | Só estrutura (skill de instruções) | — |
| `vertical-shorts` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | limpa | video-editor | Só estrutura (skill de instruções) | — |
| `audio-mixing` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | limpa | video-editor | Só estrutura (skill de instruções) | — |
| `motion-design-craft` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | limpa | motion-designer | Só estrutura (skill de instruções) | — |
| `platform-export` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | scripts locais | video-editor | Dry-run vertical + LinkedIn com vídeo sintético | — |
| `video-qa` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | scripts locais | quality-assurance-specialist, video-editor | Vídeo sintético: 1280x720, 30 fps, todas as checagens OK | — |
| `video-planning` | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/46b6dc3e4f8a5e2104d18ac13190d0d8a2fea932) | Instalada | limpa | film-director, scriptwriter | Só estrutura (skill de instruções) | — |
| `video-understanding` | [Gang-of-Beads/video-understanding-skill](https://github.com/Gang-of-Beads/video-understanding-skill/tree/5430cfbb6d072361de21b335e9dc19c6bf010b04) | Instalada | scripts locais | trend-hunter | Só estrutura (skill de instruções) | Renomeada para `video-understanding` (conflito com `motion-design` da conta). |
| `literature-review` | [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer/tree/9820740d252800ecf0b8fc066ffb5bf9659f4a51) | Instalada parcial | scripts removidos (chave OPENROUTER / APIs externas; upstream marca CRITICAL) | medical-research-analyst | Só estrutura (skill de instruções) | SKILL.md cita scripts ausentes; usar o método manual. Reativar scripts só com autorização e chave. |
| `citation-management` | [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer/tree/9820740d252800ecf0b8fc066ffb5bf9659f4a51) | Instalada parcial | scripts removidos (chave OPENROUTER / APIs externas; upstream marca CRITICAL) | medical-research-analyst | Só estrutura (skill de instruções) | SKILL.md cita scripts ausentes; usar o método manual. Reativar scripts só com autorização e chave. |
| `research-lookup` | [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer/tree/9820740d252800ecf0b8fc066ffb5bf9659f4a51) | Não instalada | script envia consulta + chave a OpenRouter; upstream marca CRITICAL | — | — | Funciona apenas via script que envia consultas e a chave OPENROUTER_API_KEY a serviço externo (Perplexity via OpenRouter); scanner do próprio upstream marca CRITICAL. Aguardando autorização e chave. |
| `scientific-writing` | [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer/tree/9820740d252800ecf0b8fc066ffb5bf9659f4a51) | Instalada | scripts locais | medical-research-analyst | Só estrutura (skill de instruções) | — |
| `scholar-evaluation` | [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer/tree/9820740d252800ecf0b8fc066ffb5bf9659f4a51) | Instalada | scripts locais; versão já remediada pelo upstream (sem rede) | medical-research-analyst | Só estrutura (skill de instruções) | — |
| `scientific-critical-thinking` | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368) | Instalada | limpa (menciona APIs só em texto) | medical-advertising-compliance-reviewer, medical-research-analyst | Só estrutura (skill de instruções) | — |
| `scientific-visualization` | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368) | Instalada | scripts locais | medical-research-analyst | Só estrutura (skill de instruções) | — |
| `statistical-analysis` | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368) | Instalada | scripts locais | medical-research-analyst | Só estrutura (skill de instruções) | — |
| `peer-review` | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368) | Instalada | scripts locais; versão já remediada pelo upstream (sem rede) | medical-research-analyst | Só estrutura (skill de instruções) | — |
| `find-skills` | [vercel-labs/skills](https://github.com/vercel-labs/skills/tree/fc1cc73bceaeba2ffa1d1d8f8a0096663f504c6b) | Instalada | limpa | skill-auditor, skill-hunter | Só estrutura (skill de instruções) | — |
| `funnel-analysis` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | fellowship-growth-strategist, growth-performance-analyst | Funções com CSV fictício: 4 etapas, maior perda identificada corretamente | Bug upstream: `__main__` chama `_demo()` e ignora os argumentos do CLI; usar as funções. Reportar ao autor. |
| `cohort-analysis` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | growth-performance-analyst | Só estrutura (skill de instruções) | — |
| `segmentation-analysis` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | healthcare-financial-intelligence-analyst | Funções: perfil por canal gerado | Bug upstream: `__main__` chama `_demo()` e ignora os argumentos do CLI; usar as funções. Reportar ao autor. |
| `time-series-analysis` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | healthcare-financial-intelligence-analyst, social-media-data-analyst | Funções com série fictícia: tendência positiva detectada | Bug upstream: `__main__` chama `_demo()` e ignora os argumentos do CLI; usar as funções. Reportar ao autor. |
| `ab-test-analysis` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | growth-performance-analyst | Funções: taxas 4,0%/5,5%, não significativo, sem SRM | Bug upstream: `__main__` chama `_demo()` e ignora os argumentos do CLI; usar as funções. Reportar ao autor. |
| `business-metrics-calculator` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | healthcare-financial-intelligence-analyst | Só demo (CLI ignora argumentos) | Bug upstream: `__main__` chama `_demo()` e ignora os argumentos do CLI; usar as funções. Reportar ao autor. |
| `dashboard-specification` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | limpa | growth-performance-analyst | Só estrutura (skill de instruções) | — |
| `executive-summary-generator` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | limpa | growth-performance-analyst | Só estrutura (skill de instruções) | — |
| `data-quality-audit` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | healthcare-financial-intelligence-analyst | CLI com leads fictícios: duplicata detectada (1 de 7) e contagem de nulos | — |
| `analysis-qa-checklist` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | quality-assurance-specialist | CLI com leads fictícios: 4 checagens, 1 alerta | — |
| `insight-synthesis` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | limpa | creative-auditor | Só estrutura (skill de instruções) | — |
| `visualization-builder` | [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills/tree/9449d363e1ae43cf1706c73bebc16774e339c427) | Instalada | scripts locais | graphic-designer, healthcare-financial-intelligence-analyst | Só estrutura (skill de instruções) | — |

## Ferramentas complementares (seção 08)

| Ferramenta | Situação no ambiente | Necessária para | Decisão |
|---|---|---|---|
| FFmpeg | presente (`/usr/bin/ffmpeg`) | vídeo, cortes, exportação | usar; nada instalado |
| Whisper (openai-whisper / faster-whisper / whisper.cpp) | ausente | transcrição local de palestras | instalar localmente quando houver gravação autorizada; o fork `itovieira84-lang/whisper.cpp` já está no projeto |
| PySceneDetect | ausente | detecção de cenas | dispensável por ora: `video-understanding` já detecta cenas com ffmpeg |
| OpenCV | ausente | enquadramento por rosto em `video-to-shorts` | opcional; sem ele o corte usa centro/fit |
| Pillow | presente (13.0) | legendas em `video-to-shorts` | usar |
| Biopython | ausente | não necessária para marketing | não instalar |
| Google Analytics MCP | não conectado | performance do site | depende de acesso autorizado à conta GA4 da Moving Health |

## Pendências

1. Rodar `claude` dentro de `movinghealth-workspace/` e conferir `/agents` e a lista de skills (teste de carregamento não executável aqui).
2. `research-lookup`: decidir se autoriza uma chave OpenRouter; até lá, pesquisa científica via PubMed/SciELO pela web.
3. `doc-coauthoring`: aguardar licença explícita da Anthropic ou usar a versão da conta se existir.
4. Reportar o bug do `__main__` aos autores de `nimrodfisher/data-analytics-skills`.
5. Transcrição local: instalar Whisper na máquina de edição quando houver gravações autorizadas.
6. Pesquisa adicional no skills.sh por termos de saúde (Skill Hunter): não executada nesta rodada.
7. As 40 skills `movinghealth-*` são rascunhos; precisam da base de conhecimento validada (thread de imersão na marca) para virar skills ativas.
