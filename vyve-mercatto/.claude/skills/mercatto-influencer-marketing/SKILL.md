---
name: mercatto-influencer-marketing
description: "Influenciadores e criadores locais para a Mercatto: seleção, briefing, contrato, roteiro e medição. Use ao planejar collab ou ação com influenciador."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-influencer-marketing

## Objetivo
Escolher criadores que combinem com a marca e gerem visita à loja mensurável.

## Gatilhos
Influenciadores e criadores locais para a Mercatto: seleção, briefing, contrato, roteiro e medição. Use ao planejar collab ou ação com influenciador.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Defina objetivo e público (família, jovens, turistas).
2. Levante perfis de Aracaju com dados públicos e data da coleta; sem números inventados.
3. Avalie fit: tom, público, histórico de marcas, risco de reputação.
4. Escreva briefing com obrigatórios (produto real, loja, marcação, aviso de publicidade) e liberdade criativa.
5. Combine medição: cupom do criador, link, contagem.
6. Registre contrato e direitos de uso de imagem (cliente decide).

## Referências profissionais
- Skills influencer-marketing (marketingskills) e ugc-and-influencer (social-media-skills).

## Exemplo
Criadora de família fictícia: roteiro 'domingo com as crianças na Mercatto', cupom exclusivo, marcação de publicidade.

## Critérios de qualidade
- Aviso de publicidade presente.
- Direitos de imagem combinados.
- Medição definida.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Perfil com seguidores comprados aparentes.
- Resultado esperado: Marcado como risco e não recomendado.

## Limitações
- Pagamento e contrato são do cliente.

## Agentes autorizados
- `retail-marketing-strategist`
- `campaign-planner`
- `social-media-manager`
