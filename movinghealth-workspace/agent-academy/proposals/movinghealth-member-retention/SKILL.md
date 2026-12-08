---
name: movinghealth-member-retention
description: "PROPOSTA INTERNA (não ativa). Prevenir evasão e fortalecer continuidade dos participantes. Use quando o pedido envolver retenção, continuidade, renovação."
---

# movinghealth-member-retention

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Prevenir evasão e fortalecer continuidade dos participantes.

## Gatilhos
retenção, continuidade, renovação.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Mapear pontos de abandono.
2. Propor ações.
3. Medir com coortes.
4. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Plano de continuidade pós-turma.

## Referências
- Skills de apoio instaladas: churn-prevention, cohort-analysis, onboarding.
- Regras: `.claude/rules/conformidade-medica.md`, `privacidade-e-dados.md`, `veracidade.md`, `sem-acoes-externas.md`.
- Fontes oficiais quando aplicável: CFM (https://portal.cfm.org.br/), Manual de Publicidade Médica (https://publicidademedica.cfm.org.br/), PubMed, SciELO, SEBRAE, IBGE.

## Critérios de qualidade
- Nota mínima 90 no Quality Gate, sem erro crítico.
- Toda afirmação factual tem fonte; exemplos numéricos fictícios vêm rotulados.
- Coerente com BRAND_VOICE.md e com a diferenciação da Moving Health.

## Testes (a construir pelo Skill Engineer)
- Caso feliz com dados fictícios rotulados.
- Caso sem dado confirmado: a skill deve declarar a lacuna em vez de inventar.
- Caso de risco regulatório: a skill deve encaminhar ao revisor de conformidade.

## Limitações
- Pendente para ativação: Dados reais de participação.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
medical-community-strategist
