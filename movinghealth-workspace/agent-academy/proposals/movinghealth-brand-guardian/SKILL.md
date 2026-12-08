---
name: movinghealth-brand-guardian
description: "PROPOSTA INTERNA (não ativa). Checklist de marca por peça. Use quando o pedido envolver revisão de marca."
---

# movinghealth-brand-guardian

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Checklist de marca por peça.

## Gatilhos
revisão de marca.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Voz.
2. Identidade visual.
3. Nomes de produto.
4. Diferenciação.
5. Parecer.
6. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Parecer sobre carrossel.

## Referências
- Skills de apoio instaladas: brand, design-principles.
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
- Pendente para ativação: Manual de marca.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
brand-guardian
