---
name: mercatto-store-traffic-analysis
description: "Análise de movimento das lojas: horários de pico, dias, clima, campanhas e sazonalidade. Use quando houver dados de venda, pedidos ou contagem por loja, ou para planejar como coletá-los."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-store-traffic-analysis

## Objetivo
Entender quando e por que as pessoas vão às lojas, para ajustar conteúdo e ações.

## Gatilhos
Análise de movimento das lojas: horários de pico, dias, clima, campanhas e sazonalidade. Use quando houver dados de venda, pedidos ou contagem por loja, ou para planejar como coletá-los.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Confirme a origem e a autorização dos dados (caixa, delivery, contagem). Sem dados, entregue só o plano de coleta.
2. Valide os dados (nulos, duplicados, datas) com data-quality-audit.
3. Analise por hora, dia da semana, loja e período; cruze com temperatura e campanhas quando houver.
4. Separe correlação de causa: campanha + calor ao mesmo tempo não prova efeito da campanha.
5. Entregue gráfico simples e 3 decisões práticas.

## Referências profissionais
- Skills time-series-analysis, segmentation-analysis, data-quality-audit (nimrodfisher).
- Google Business Profile, horários populares: https://support.google.com/business/

## Exemplo
Dados fictícios de teste: pico de sábado 15h-18h; recomendação de Story às 14h no sábado.

## Critérios de qualidade
- Fonte dos dados registrada.
- Limitações declaradas.
- Sem número inventado.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Planilha com 5% de dias sem registro.
- Resultado esperado: A análise aponta a lacuna antes de concluir tendência.

## Limitações
- Depende de dados do cliente; Google Maps não dá número absoluto de visitas.

## Agentes autorizados
- `local-growth-analyst`
- `growth-performance-analyst`
- `retail-marketing-strategist`
