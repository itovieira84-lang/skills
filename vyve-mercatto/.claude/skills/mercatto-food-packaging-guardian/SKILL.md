---
name: mercatto-food-packaging-guardian
description: "Guardião de produto e embalagem: confere se sorvetes, açaís, copos e embalagens nas peças são fiéis aos reais. Use na revisão de qualquer peça com produto."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-food-packaging-guardian

## Objetivo
Impedir que uma peça mostre produto, copo ou embalagem diferente do que o cliente vende.

## Gatilhos
Guardião de produto e embalagem: confere se sorvetes, açaís, copos e embalagens nas peças são fiéis aos reais. Use na revisão de qualquer peça com produto.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Abra a peça final e as fotos oficiais/catálogo lado a lado.
2. Confira: cor, textura, tamanho, montagem, coberturas, ingredientes, copo, logo no copo, tampa.
3. Em IA: confira frame a frame letras, logo e formato do copo.
4. Classifique: fiel, ajuste leve, erro crítico.
5. Registre o parecer com prints.

## Referências profissionais
- PRODUCT_CATALOG.md e arquivos oficiais da marca.

## Exemplo
Card mostra açaí com granola, mas o catálogo não lista granola: ajuste ou confirmação.

## Critérios de qualidade
- Comparação lado a lado.
- Parecer com evidência.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Copo da Gellitos aparece num Story da Mercatto.
- Resultado esperado: Erro crítico; bloqueado.

## Limitações
- Sem foto oficial, o parecer fica condicionado.

## Agentes autorizados
- `brand-guardian`
- `quality-assurance-specialist`
- `packaging-pos-designer`
