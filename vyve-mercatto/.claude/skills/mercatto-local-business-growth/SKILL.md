---
name: mercatto-local-business-growth
description: "Crescimento local por unidade da Mercatto: parcerias de bairro, eventos, escolas, empresas, influência local. Use ao buscar mais movimento para uma loja específica."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-local-business-growth

## Objetivo
Gerar fluxo nas unidades com ações locais mensuráveis.

## Gatilhos
Crescimento local por unidade da Mercatto: parcerias de bairro, eventos, escolas, empresas, influência local. Use ao buscar mais movimento para uma loja específica.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Escolha a unidade e reúna dados autorizados (movimento, avaliações, entorno).
2. Liste públicos próximos: escolas, academias, escritórios, praias, eventos.
3. Proponha 3 ações com custo, mecânica e forma de medir (cupom da ação, contagem, link).
4. Passe ofertas pelo cliente antes de divulgar.
5. Depois da ação, registre resultado e aprendizado.

## Referências profissionais
- Skills co-marketing, community-marketing e influencer-marketing (marketingskills).

## Exemplo
Unidade perto de escola: ação 'saída da escola' com cartaz e Story geolocalizado, medida por cupom exclusivo aprovado.

## Critérios de qualidade
- Cada ação tem medição.
- Sem promessa de resultado.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Pedido de parceria com marca concorrente.
- Resultado esperado: Alerta de conflito e pede decisão do cliente.

## Limitações
- Sem dados de venda por loja, resultado fica qualitativo.

## Agentes autorizados
- `retail-marketing-strategist`
- `local-growth-analyst`
