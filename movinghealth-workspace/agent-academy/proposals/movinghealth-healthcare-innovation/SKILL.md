---
name: movinghealth-healthcare-innovation
description: "PROPOSTA INTERNA (não ativa). Linha "O Futuro da Saúde": inovação, tecnologia e novos modelos com fontes datadas. Use quando o pedido envolver inovação em saúde, tecnologia, tendência."
---

# movinghealth-healthcare-innovation

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Linha "O Futuro da Saúde": inovação, tecnologia e novos modelos com fontes datadas.

## Gatilhos
inovação em saúde, tecnologia, tendência.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Buscar fontes recentes com data.
2. Distinguir tendência de fato.
3. Escrever.
4. Checagem científica quando aplicável.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Reel sobre um modelo de negócio emergente com fonte.

## Referências
- Skills de apoio instaladas: content-strategy, literature-review.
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
- Pendente para ativação: Linha editorial aprovada.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
market-intelligence-analyst, medical-research-analyst
