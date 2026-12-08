---
name: movinghealth-healthcare-marketing
description: "PROPOSTA INTERNA (não ativa). Planejar marketing ético para profissionais e negócios da saúde. Use quando o pedido envolver marketing médico, presença digital, jornada do paciente."
---

# movinghealth-healthcare-marketing

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Planejar marketing ético para profissionais e negócios da saúde.

## Gatilhos
marketing médico, presença digital, jornada do paciente.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Ler AUDIENCE_PERSONAS.md.
2. Definir objetivo e canal.
3. Aplicar regras do CFM.
4. Planejar peças e métricas.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Plano de conteúdo do módulo Marketing.

## Referências
- Skills de apoio instaladas: marketing-plan, content-strategy, social-strategy.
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
- Pendente para ativação: Conteúdo oficial do módulo 02.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
campaign-planner, content-strategist
