---
name: movinghealth-financial-management
description: "PROPOSTA INTERNA (não ativa). Produzir conteúdos do módulo Financeiro com números ilustrativos claramente marcados e validação profissional. Use quando o pedido envolver precificação, custos, fluxo de caixa, rentabilidade."
---

# movinghealth-financial-management

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Produzir conteúdos do módulo Financeiro com números ilustrativos claramente marcados e validação profissional.

## Gatilhos
precificação, custos, fluxo de caixa, rentabilidade.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Definir o conceito.
2. Usar exemplo fictício rotulado como tal.
3. Calcular com business-metrics-calculator quando cabível.
4. Validação humana financeira/contábil.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Carrossel "Quanto sobra da sua consulta?" com exemplo fictício.

## Referências
- Skills de apoio instaladas: business-metrics-calculator, visualization-builder.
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
- Pendente para ativação: Revisor financeiro humano designado.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
healthcare-financial-intelligence-analyst
