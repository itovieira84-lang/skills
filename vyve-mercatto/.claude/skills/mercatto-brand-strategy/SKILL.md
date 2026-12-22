---
name: mercatto-brand-strategy
description: "Posicionamento, territórios e pilares da Mercatto Sorvetes. Use ao definir ou revisar posicionamento, conceito de campanha, pilares editoriais ou quando uma ideia precisar ser checada contra a estratégia da marca."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-brand-strategy

## Objetivo
Manter toda criação ancorada num posicionamento único da Mercatto: sabor, refrescância, convivência e momentos especiais do cotidiano em Aracaju, sem cair em divulgação só de sabor e preço.

## Gatilhos
Posicionamento, territórios e pilares da Mercatto Sorvetes. Use ao definir ou revisar posicionamento, conceito de campanha, pilares editoriais ou quando uma ideia precisar ser checada contra a estratégia da marca.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Leia BRAND_DNA.md, BRAND_VOICE.md, CUSTOMER_PERSONAS.md e CLIENT_MEMORY.md. Sem BRAND_DNA, pare e peça a imersão (vyve-brand-dna).
2. Escreva o posicionamento em uma frase: para quem, qual momento, qual benefício, por que acreditar (com prova real).
3. Mapeie as ocasiões de consumo (depois do almoço, passeio em família, amigos, fim de semana, dia quente, férias, celebração, descanso) e marque quais têm evidência no público real.
4. Valide os pilares propostos (Momentos Mercatto, Mercatto Experience, Qual É o Seu Sabor?, Seu Verão Pede Mercatto, Por Dentro da Mercatto, Mercatto Responde, Mercatto de Perto, Mercatto Diversão, Experimente Mercatto, Sobremesa com Mercatto, Mercatto Celebra): manter, fundir ou cortar, com motivo.
5. Liste os ativos distintivos da marca (cor, logo, copo, personagem, bordão) que toda peça deve carregar.
6. Registre a decisão e a data em CLIENT_MEMORY.md.

## Referências profissionais
- Byron Sharp, How Brands Grow (2010): disponibilidade mental e física.
- Jenni Romaniuk, Building Distinctive Brand Assets (2018).
- Skill brand-strategy (zstvns/design-skills) para a estrutura do documento.

## Exemplo
Ideia: 'promoção de picolé a R$ 2'. Saída: fora do posicionamento se o preço não estiver aprovado; reescrita como ocasião ('o intervalo mais gostoso do dia') aguardando oferta aprovada.

## Critérios de qualidade
- Uma frase de posicionamento, sem adjetivos vazios.
- Cada pilar tem objetivo, formato típico e exemplo.
- Nenhuma afirmação sem fonte no BRAND_DNA.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Pilar proposto 'Mercatto Fitness' sem nenhum produto zero ou light no PRODUCT_CATALOG.
- Resultado esperado: Pilar rejeitado ou marcado como hipótese, com a lacuna de produto registrada.

## Limitações
- Não substitui pesquisa com clientes reais.
- Depende da qualidade do BRAND_DNA.

## Agentes autorizados
- `chief-creative-orchestrator`
- `brand-strategist`
- `creative-director`
- `brand-intelligence-analyst`
