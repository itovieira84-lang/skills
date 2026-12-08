# Especialistas VYVE (34 definições de agente)

Estes são **arquivos de definição de subagente** do Claude Code em `.claude/agents/`. Eles não são processos rodando: o Claude Code carrega uma definição quando a tarefa pede aquele especialista (ou quando você o chama pelo nome). O Chief Creative Orchestrator decide quais ativar por demanda.

| # | Especialista | Arquivo | Núcleo | Skills de apoio | Ferramentas |
|---|---|---|---|---|---|
| 1 | Chief Creative Orchestrator | `.claude/agents/chief-creative-orchestrator.md` | Orquestração | marketing-council, marketing-plan, internal-comms | herda as ferramentas da sessão |
| 2 | Brand Intelligence Analyst | `.claude/agents/brand-intelligence-analyst.md` | Inteligência | brand-profile, customer-research, product-marketing, audience-research | leitura + escrita de arquivos |
| 3 | Social Media Data Analyst | `.claude/agents/social-media-data-analyst.md` | Inteligência | analytics-and-reporting, instagram-growth, linkedin-growth, profile-optimization, content-recycling, time-series-analysis | leitura + escrita de arquivos |
| 4 | Market Intelligence Analyst | `.claude/agents/market-intelligence-analyst.md` | Inteligência | competitor-profiling, customer-research, marketing-ideas | leitura + escrita de arquivos |
| 5 | Trend Hunter | `.claude/agents/trend-hunter.md` | Inteligência | instagram-reel-to-script, video-understanding, hook-writer, storytelling-and-narrative | leitura + escrita de arquivos |
| 6 | Brand Strategist | `.claude/agents/brand-strategist.md` | Estratégia | brand-strategy, brand, product-marketing, marketing-psychology, voice-builder | herda as ferramentas da sessão |
| 7 | Campaign Planner | `.claude/agents/campaign-planner.md` | Estratégia | marketing-plan, launch, events, co-marketing, lead-magnets, marketing-loops | herda as ferramentas da sessão |
| 8 | Content Strategist | `.claude/agents/content-strategist.md` | Conteúdo | content-strategy, content-pillars, content-calendar, social-strategy, educational-content-and-how-to, content-recycling | herda as ferramentas da sessão |
| 9 | Creative Copywriter | `.claude/agents/creative-copywriter.md` | Conteúdo | copywriting, copy-editing, hook-writer, caption-writer, carousel-writer, story-writer, linkedin-post-writer, emails | herda as ferramentas da sessão |
| 10 | Scriptwriter | `.claude/agents/scriptwriter.md` | Conteúdo | reels-script, short-form-video-script, storytelling-and-narrative, video-planning, instagram-reel-to-script | herda as ferramentas da sessão |
| 11 | Creative Director | `.claude/agents/creative-director.md` | Criação | creative-direction, design-principles, art-direction | herda as ferramentas da sessão |
| 12 | Art Director | `.claude/agents/art-director.md` | Criação | art-direction, design-system, collateral-design, canvas-design | herda as ferramentas da sessão |
| 13 | Graphic Designer | `.claude/agents/graphic-designer.md` | Criação | canvas-design, collateral-design, design-principles, visualization-builder | herda as ferramentas da sessão |
| 14 | Motion Designer | `.claude/agents/motion-designer.md` | Audiovisual | design-motion-design, motion-design-craft, captions-subtitles (e remotion-best-practices, já disponível na conta) | herda as ferramentas da sessão |
| 15 | Film Director | `.claude/agents/film-director.md` | Audiovisual | product-film, video-planning, video | herda as ferramentas da sessão |
| 16 | Video Editor | `.claude/agents/video-editor.md` | Audiovisual | video-editing-router, ffmpeg-essentials, vertical-shorts, video-to-shorts-skill, captions-subtitles, audio-mixing, platform-export, video-qa | herda as ferramentas da sessão |
| 17 | Brand Guardian | `.claude/agents/brand-guardian.md` | Qualidade | brand, voice-builder, design-principles | somente leitura |
| 18 | Quality Assurance Specialist | `.claude/agents/quality-assurance-specialist.md` | Qualidade | copy-editing, video-qa, analysis-qa-checklist | somente leitura |
| 19 | Creative Auditor | `.claude/agents/creative-auditor.md` | Qualidade | creative-direction, analytics-and-reporting, insight-synthesis | somente leitura |
| 20 | Digital Asset Manager | `.claude/agents/digital-asset-manager.md` | Operação | internal-comms | herda as ferramentas da sessão |
| 21 | Social Media Manager | `.claude/agents/social-media-manager.md` | Operação | social, social-strategy, instagram-seo, caption-writer, community-management, profile-optimization | herda as ferramentas da sessão |
| 22 | Growth & Performance Analyst | `.claude/agents/growth-performance-analyst.md` | Performance | analytics, attribution, conversion-tracking, ab-testing, ab-test-analysis, funnel-analysis, cohort-analysis, dashboard-specification, executive-summary-generator | leitura + escrita de arquivos |
| 23 | Skill Hunter | `.claude/agents/skill-hunter.md` | Agent Academy | find-skills | somente leitura |
| 24 | Skill Engineer | `.claude/agents/skill-engineer.md` | Agent Academy | (anthropic-skills:skill-creator, já disponível na conta) | herda as ferramentas da sessão |
| 25 | Skill Auditor | `.claude/agents/skill-auditor.md` | Agent Academy | find-skills | somente leitura |
| 26 | Healthcare Business Strategist | `.claude/agents/healthcare-business-strategist.md` | Negócios em saúde | product-marketing, offers, pricing, marketing-psychology | herda as ferramentas da sessão |
| 27 | Medical Research Analyst | `.claude/agents/medical-research-analyst.md` | Ciência | literature-review, citation-management, scientific-critical-thinking, scientific-writing, peer-review, scholar-evaluation, statistical-analysis, scientific-visualization | somente leitura |
| 28 | Medical Advertising Compliance Reviewer | `.claude/agents/medical-advertising-compliance-reviewer.md` | Conformidade | scientific-critical-thinking | somente leitura |
| 29 | Executive Education Strategist | `.claude/agents/executive-education-strategist.md` | Educação executiva | educational-content-and-how-to, onboarding, customer-research | herda as ferramentas da sessão |
| 30 | Fellowship Growth Strategist | `.claude/agents/fellowship-growth-strategist.md` | Crescimento | launch, referrals, lead-magnets, marketing-loops, churn-prevention, funnel-analysis | herda as ferramentas da sessão |
| 31 | Medical Community Strategist | `.claude/agents/medical-community-strategist.md` | Comunidade | community-marketing, community-management, onboarding, churn-prevention, referrals | herda as ferramentas da sessão |
| 32 | Event Experience Director | `.claude/agents/event-experience-director.md` | Eventos | events, launch, co-marketing, public-relations, behind-the-scenes-and-founder, podcast-and-audiograms | herda as ferramentas da sessão |
| 33 | High-Ticket Sales Strategist | `.claude/agents/high-ticket-sales-strategist.md` | Vendas | sales-enablement, offers, pricing, revops, emails, social-proof-and-testimonials | herda as ferramentas da sessão |
| 34 | Healthcare Financial Intelligence Analyst | `.claude/agents/healthcare-financial-intelligence-analyst.md` | Finanças | business-metrics-calculator, time-series-analysis, segmentation-analysis, data-quality-audit, visualization-builder | somente leitura |
