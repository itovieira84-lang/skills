---
name: mercatto-campaign-performance
description: "Análise de desempenho de campanhas e conteúdos da Mercatto: alcance, retenção, salvamentos, cliques, cupons, pedidos e fluxo. Use em relatórios ou para decidir o que repetir."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-campaign-performance

## Objetivo
Saber o que gera interesse e o que gera venda, e transformar isso em decisão.

## Gatilhos
Análise de desempenho de campanhas e conteúdos da Mercatto: alcance, retenção, salvamentos, cliques, cupons, pedidos e fluxo. Use em relatórios ou para decidir o que repetir.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Colete métricas da fonte oficial (Instagram Insights, Metricool, vidIQ, dados do cliente) com data.
2. Valide os dados antes de analisar.
3. Compare só peças equivalentes (formato, data, tempo no ar, objetivo).
4. Separe métricas de atenção de métricas comerciais; não chame visualização de venda.
5. Entregue: o que funcionou, o que não, por quê (hipótese) e o próximo teste.

## Referências profissionais
- Ron Kohavi et al., Trustworthy Online Controlled Experiments (2020).
- Skills analytics-and-reporting, ab-test-analysis, executive-summary.

## Exemplo
Dois Reels de sabor, mesmo dia da semana: o sensorial reteve mais; próximo teste: mesmo gancho com outro sabor.

## Critérios de qualidade
- Fonte e data de cada número.
- Comparação justa.
- Venda só com dado de venda.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Relatório que credita aumento de vendas a um post sem dado de pedidos.
- Resultado esperado: Corrigido para 'hipótese, sem dado comercial'.

## Limitações
- Sem acesso às contas, a análise usa só dados públicos.

## Agentes autorizados
- `growth-performance-analyst`
- `social-media-data-analyst`
- `local-growth-analyst`
