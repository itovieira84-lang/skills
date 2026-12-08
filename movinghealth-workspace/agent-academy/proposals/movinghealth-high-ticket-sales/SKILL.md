---
name: movinghealth-high-ticket-sales
description: "PROPOSTA INTERNA (não ativa). Argumentário e qualificação para venda consultiva do Fellowship. Use quando o pedido envolver venda consultiva, objeções, proposta de valor."
---

# movinghealth-high-ticket-sales

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Argumentário e qualificação para venda consultiva do Fellowship.

## Gatilhos
venda consultiva, objeções, proposta de valor.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Ler COMMERCIAL_STRATEGY.md.
2. Qualificar perfil.
3. Mapear objeções reais.
4. Escrever respostas verdadeiras.
5. Conformidade.
6. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Argumentário para reunião comercial.

## Referências
- Skills de apoio instaladas: sales-enablement, offers, pricing.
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
- Pendente para ativação: Objeções reais coletadas pelo comercial.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
high-ticket-sales-strategist
