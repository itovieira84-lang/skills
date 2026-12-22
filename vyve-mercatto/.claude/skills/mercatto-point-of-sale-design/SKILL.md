---
name: mercatto-point-of-sale-design
description: "Materiais de ponto de venda: cardápios, cartazes, displays, adesivos, totens, vitrine e comunicação de balcão. Use ao criar qualquer material físico de loja."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-point-of-sale-design

## Objetivo
Comunicar sabores, campanhas e ofertas aprovadas na loja de forma clara e bonita.

## Gatilhos
Materiais de ponto de venda: cardápios, cartazes, displays, adesivos, totens, vitrine e comunicação de balcão. Use ao criar qualquer material físico de loja.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Confirme medidas, local de instalação e material com o cliente/fornecedor.
2. Defina a leitura: o que o cliente precisa saber em 3 s a 2 m de distância.
3. Use fotos reais de produto e cores oficiais.
4. Confira preços e condições contra a tabela aprovada pelo cliente.
5. Entregue editável, arquivo de impressão (CMYK, sangria, resolução 300 dpi na escala final) e mockup no ambiente.

## Referências profissionais
- Paco Underhill, Why We Buy.
- Skill collateral-design (zstvns).

## Exemplo
Cartaz A3 'Sabores do verão': título curto, 4 fotos de sabores reais, logo, sem preço até aprovação.

## Critérios de qualidade
- Texto legível à distância.
- Preço só com aprovação.
- Arquivo pronto para gráfica.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Cardápio com preço copiado de post antigo.
- Resultado esperado: Bloqueado até confirmação da tabela atual.

## Limitações
- Instalação física é com a equipe da loja.

## Agentes autorizados
- `packaging-pos-designer`
- `graphic-designer`
- `retail-marketing-strategist`
