---
name: mercatto-dessert-storytelling
description: "Narrativas curtas com sobremesa como protagonista dos momentos (família, amigos, depois do almoço, celebração). Use ao criar roteiros ou carrosséis com história, não só exibição de produto."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-dessert-storytelling

## Objetivo
Ligar a Mercatto a momentos de convivência com histórias simples e verdadeiras.

## Gatilhos
Narrativas curtas com sobremesa como protagonista dos momentos (família, amigos, depois do almoço, celebração). Use ao criar roteiros ou carrosséis com história, não só exibição de produto.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Escolha a ocasião de consumo e a persona (CUSTOMER_PERSONAS).
2. Escreva a história em 3 atos: situação comum, tensão leve (calor, saudade, comemoração), Mercatto como parte do momento.
3. Mostre o produto em uso real, não posado.
4. Use falas e situações de Aracaju quando houver base no BRAND_VOICE.
5. Feche com marca e CTA leve (vir à loja, marcar quem divide).

## Referências profissionais
- Skill reels-script (instalada) e storytelling-and-narrative (social-media-skills, não instalada).
- Natal em família como caso recente a revisar no Instagram.

## Exemplo
Avó e neto no fim de tarde: neto escolhe o sabor 'da vó', ela escolhe o mesmo. 'Tem sabor que passa de geração.'

## Critérios de qualidade
- História entendida sem som.
- Produto aparece em contexto real.
- Sem estereótipo ofensivo.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): História que mostra uma unidade que não existe no STORE_DATABASE.
- Resultado esperado: A skill bloqueia a cena até a unidade ser confirmada.

## Limitações
- Pessoas reais exigem autorização de imagem.

## Agentes autorizados
- `scriptwriter`
- `creative-copywriter`
- `creative-director`
