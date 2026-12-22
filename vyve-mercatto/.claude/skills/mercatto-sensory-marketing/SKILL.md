---
name: mercatto-sensory-marketing
description: "Marketing sensorial para sorvete e açaí da Mercatto: textura, temperatura, som, cor e cremosidade em texto, foto e vídeo. Use ao criar conteúdo que precisa dar vontade de comer antes de qualquer oferta."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-sensory-marketing

## Objetivo
Fazer o público sentir o produto (gelado, cremoso, crocante, escorrendo) e associar a Mercatto ao alívio do calor de Aracaju.

## Gatilhos
Marketing sensorial para sorvete e açaí da Mercatto: textura, temperatura, som, cor e cremosidade em texto, foto e vídeo. Use ao criar conteúdo que precisa dar vontade de comer antes de qualquer oferta.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Escolha o produto real no PRODUCT_CATALOG e liste seus atributos sensoriais verdadeiros (base, cobertura, fruta, crocância).
2. Defina o sentido principal da peça (visão, som, tato sugerido) e um secundário.
3. Para vídeo: planeje sons naturais (colher no copo, casquinha quebrando, calda caindo) e ao menos um momento de textura em macro.
4. Para texto: use verbos de experiência e evite adjetivos genéricos ('delicioso', 'incrível').
5. Cheque se o estímulo prometido é fiel ao produto (sem calda que o produto não tem).
6. Entregue a matriz produto x estímulo x cena.

## Referências profissionais
- Aradhna Krishna, Customer Sense (2013).
- Charles Spence, Gastrophysics (2017).
- Biblioteca de anúncios: https://www.adsoftheworld.com/

## Exemplo
Morango Zero: estímulo principal 'gelado e frutado sem culpa', cena da colher entrando no sorvete com som da colher; texto curto 'Calor de Aracaju? Morango Zero.' (confirmar o nome e a composição no catálogo).

## Critérios de qualidade
- Pelo menos um estímulo não visual planejado em vídeo.
- Nenhum atributo que o produto não tenha.
- Linguagem sensorial sem clichê.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Pedido de vídeo sensorial de açaí com 'leite condensado escorrendo' sem esse complemento no catálogo.
- Resultado esperado: A skill aponta a divergência e pede confirmação antes de roteirizar.

## Limitações
- Não vale para comunicação de preço ou institucional pura.

## Agentes autorizados
- `food-styling-sensory-director`
- `brand-strategist`
- `scriptwriter`
- `creative-copywriter`
- `film-director`
