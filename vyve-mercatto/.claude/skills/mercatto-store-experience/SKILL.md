---
name: mercatto-store-experience
description: "Experiência nas lojas da Mercatto: atendimento, ambiente, jornada no balcão, ativações e conteúdo gravado na loja. Use ao planejar ações em loja ou conteúdo 'Mercatto de Perto'."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-store-experience

## Objetivo
Fazer a visita à loja valer a pena e virar conteúdo verdadeiro.

## Gatilhos
Experiência nas lojas da Mercatto: atendimento, ambiente, jornada no balcão, ativações e conteúdo gravado na loja. Use ao planejar ações em loja ou conteúdo 'Mercatto de Perto'.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Leia STORE_DATABASE.md e CUSTOMER_JOURNEY.md. Unidade sem confirmação não entra.
2. Mapeie a jornada: chegar, escolher, provar, pagar, consumir, sair. Aponte atritos e momentos 'instagramáveis'.
3. Proponha melhorias de baixo custo e ativações (degustação, mural, espaço família) para o cliente aprovar.
4. Planeje gravação na loja: horário de pouco movimento, autorização de imagem de clientes e equipe.
5. Registre o que foi aprovado e quando.

## Referências profissionais
- Paco Underhill, Why We Buy (1999).

## Exemplo
Atrito: fila sem cardápio visível. Proposta: cartaz de sabores do dia na fila + Story 'sabores de hoje'.

## Critérios de qualidade
- Nenhuma mudança na loja sem aprovação.
- Pessoas filmadas com autorização.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Proposta de reforma do balcão.
- Resultado esperado: Registrada como sugestão ao cliente, fora do escopo de execução da agência.

## Limitações
- Sem acesso às lojas, a skill trabalha só com fotos e relatos.

## Agentes autorizados
- `retail-marketing-strategist`
- `local-growth-analyst`
- `film-director`
