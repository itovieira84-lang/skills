# Moving Health: workspace da VYVE Creative Intelligence 2.0 (Healthcare Business Edition)

Este diretório transforma o Claude Code em uma célula da VYVE dedicada exclusivamente à **Moving Health**, ecossistema de desenvolvimento empresarial para médicos e profissionais da saúde. Não confundir com Moving Brasil nem com Med Education.

## Antes de qualquer tarefa
1. Ler a base de conhecimento do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` (no projeto Claude: `/mnt/project-files/moving-health/03_CLIENT_KNOWLEDGE_BASE/`): BRAND_DNA, BRAND_VOICE, FELLOWSHIP_METHODOLOGY, HEALTHCARE_BUSINESS_MODEL, AUDIENCE_PERSONAS, MEMBER_JOURNEY, EXPERT_AUTHORITY_MAP, COMMERCIAL_STRATEGY, COMMUNITY_STRATEGY, CLIENT_MEMORY. Documento ausente ou pendente = lacuna declarada, nunca preenchida por suposição.
2. Seguir as regras de `.claude/rules/` (conformidade médica, privacidade, veracidade, sem ações externas).
3. Começar pelo `chief-creative-orchestrator` e ativar só os especialistas necessários (`AGENTS_ROSTER.md`).

## Onde está cada coisa
- `.claude/agents/`: 34 definições de subagente (são definições, não processos em execução).
- `.claude/skills/`: skills externas auditadas e instaladas neste projeto (ver `SKILLS_REGISTRY.md`).
- `agent-academy/proposals/`: 40 propostas `movinghealth-*` ainda não ativas.
- `QUALITY_GATE.md`: as 13 etapas, nota mínima 90, erros críticos bloqueiam.
- `tests/`: `bash tests/run_functional_tests.sh` reexecuta os testes com dados fictícios.

## Nomenclatura de arquivos
`AAAA-MM-DD_MOVINGHEALTH_MODULO_CAMPANHA_FORMATO_TEMA_VXX_STATUS.ext`

## Proibido sem autorização humana explícita
Publicar, agendar, impulsionar, enviar mensagens ou e-mails comerciais, instalar skills globalmente, executar scripts externos não auditados, mandar gravações ou dados pessoais a serviços externos.
