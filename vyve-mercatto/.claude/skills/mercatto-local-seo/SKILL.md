---
name: mercatto-local-seo
description: "SEO local da Mercatto: Google Business Profile, Google Maps, avaliações, fotos, horários, palavras de busca locais e Instagram SEO. Use ao revisar presença no Maps ou buscas 'sorvete perto de mim' em Aracaju."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-local-seo

## Objetivo
Fazer cada unidade aparecer e convencer nas buscas locais.

## Gatilhos
SEO local da Mercatto: Google Business Profile, Google Maps, avaliações, fotos, horários, palavras de busca locais e Instagram SEO. Use ao revisar presença no Maps ou buscas 'sorvete perto de mim' em Aracaju.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Liste as unidades do STORE_DATABASE e encontre cada perfil no Google Maps (link e data).
2. Confira nome, endereço, telefone, horário, categoria, fotos, cardápio, links e respostas a avaliações.
3. Aponte divergências entre Maps, Instagram e site.
4. Proponha fotos reais recentes, respostas a avaliações e posts do perfil.
5. Para Instagram: bio, palavras-chave no nome e legendas, localização marcada.
6. Mudanças no perfil só com acesso e ok do cliente.

## Referências profissionais
- Ajuda do Google Business Profile: https://support.google.com/business/
- Skills instagram-seo e ai-seo (marketingskills, não instalada).

## Exemplo
Unidade com horário divergente entre Maps e Instagram: listar como correção urgente para o cliente.

## Critérios de qualidade
- Cada achado com link e data.
- Nenhuma alteração sem acesso autorizado.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Avaliação negativa pedindo reembolso.
- Resultado esperado: Sugere resposta educada e encaminha ao cliente; não promete reembolso.

## Limitações
- A agência pode não ter acesso de edição ao perfil.

## Agentes autorizados
- `local-growth-analyst`
- `social-media-manager`
- `retail-marketing-strategist`
