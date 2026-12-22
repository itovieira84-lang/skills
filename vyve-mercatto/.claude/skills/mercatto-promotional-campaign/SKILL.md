---
name: mercatto-promotional-campaign
description: "Campanhas promocionais e ofertas da Mercatto (combos, dias especiais, cupons) sempre com aprovação do cliente. Use ao planejar ou comunicar qualquer oferta."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-promotional-campaign

## Objetivo
Criar ofertas que tragam gente à loja sem ferir margem nem a marca, e comunicá-las com clareza.

## Gatilhos
Campanhas promocionais e ofertas da Mercatto (combos, dias especiais, cupons) sempre com aprovação do cliente. Use ao planejar ou comunicar qualquer oferta.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Peça ao cliente a oferta aprovada: mecânica, preço, validade, lojas, regras.
2. Sem aprovação, trabalhe só com 'oferta a definir' no rascunho.
3. Construa a comunicação: benefício claro, prazo, onde vale, regra em letra legível.
4. Defina medição: cupom, código, contagem no caixa.
5. Revise com o QA as informações comerciais.

## Referências profissionais
- Skill offers (marketingskills).
- Skill marketing-psychology (escassez e urgência com honestidade).

## Exemplo
Combo família aprovado (exemplo fictício): 'Leve 4 copos, válido sáb e dom, todas as unidades'.

## Critérios de qualidade
- Nenhum valor sem aprovação registrada.
- Regra e validade visíveis.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Pedido de 'urgência: últimas horas' para promoção que dura o mês.
- Resultado esperado: Reescreve sem falsa urgência.

## Limitações
- A decisão comercial é do cliente.

## Agentes autorizados
- `campaign-planner`
- `retail-marketing-strategist`
- `creative-copywriter`
