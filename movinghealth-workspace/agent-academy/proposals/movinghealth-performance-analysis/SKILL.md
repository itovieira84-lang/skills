---
name: movinghealth-performance-analysis
description: "PROPOSTA INTERNA (não ativa). Relatórios de performance integrando marketing, vendas, eventos e comunidade. Use quando o pedido envolver performance, relatório, dashboard."
---

# movinghealth-performance-analysis

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Relatórios de performance integrando marketing, vendas, eventos e comunidade.

## Gatilhos
performance, relatório, dashboard.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Coletar dados autorizados.
2. Validar qualidade.
3. Analisar.
4. Transformar em aprendizados.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Relatório mensal.

## Referências
- Skills de apoio instaladas: analytics, dashboard-specification, executive-summary-generator.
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
- Pendente para ativação: Acesso autorizado às contas.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
growth-performance-analyst
