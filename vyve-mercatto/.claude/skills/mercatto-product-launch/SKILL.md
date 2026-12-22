---
name: mercatto-product-launch
description: "Lançamento de sabor, linha ou produto novo da Mercatto. Use quando houver novidade confirmada no catálogo."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-product-launch

## Objetivo
Fazer o público querer provar o novo produto na primeira semana.

## Gatilhos
Lançamento de sabor, linha ou produto novo da Mercatto. Use quando houver novidade confirmada no catálogo.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Confirme o produto: nome, composição, preço, data, lojas, quantidade.
2. Planeje fases: teaser (sem revelar demais), revelação, prova (reações reais), sustentação.
3. Produza fotos e vídeos com food-styling antes da revelação.
4. Atualize PRODUCT_CATALOG.md no dia do lançamento.
5. Meça: pedidos do produto, menções, perguntas.

## Referências profissionais
- Skill launch (marketingskills).
- Skill mercatto-ice-cream-commercial.

## Exemplo
Novo sabor fictício 'Cupuaçu Cremoso': Story teaser com textura desfocada, Reels de revelação, Story com reações de clientes autorizados.

## Critérios de qualidade
- Nome e composição conferidos.
- Data alinhada com estoque.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Teaser marcado para antes da confirmação da data.
- Resultado esperado: Bloqueado até a data estar confirmada.

## Limitações
- Lançamento depende de estoque e produção do cliente.

## Agentes autorizados
- `campaign-planner`
- `creative-director`
- `content-strategist`
