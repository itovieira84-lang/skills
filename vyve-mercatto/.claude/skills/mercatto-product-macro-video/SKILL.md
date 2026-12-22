---
name: mercatto-product-macro-video
description: "Vídeo macro e slow motion de produto (textura, calda, crocância, gotas, colher). Use ao planejar ou avaliar cenas de detalhe de sorvete e açaí."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-product-macro-video

## Objetivo
Mostrar a textura real do produto em detalhe para gerar desejo.

## Gatilhos
Vídeo macro e slow motion de produto (textura, calda, crocância, gotas, colher). Use ao planejar ou avaliar cenas de detalhe de sorvete e açaí.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Escolha a textura protagonista (cremosidade, crocante, fruta, calda).
2. Defina câmera e taxa: 60 a 120 fps para slow motion; lente macro ou close; foco manual.
3. Luz: contraluz ou lateral dura para brilho; fundo escuro ou na cor da marca.
4. Movimento: deslize lento, foco em transição ou produto em movimento (colher, calda).
5. Grave som separado (colher, crocante) para sound design.
6. Confira em tela de celular se a textura lê.

## Referências profissionais
- Skill mercatto-food-photography.
- Walter Murch, In the Blink of an Eye (ritmo).
- EBU R128 para nível de áudio.

## Exemplo
Cena: calda de chocolate caindo em espiral sobre bola de creme, 120 fps, 3 s, som de calda gravado à parte.

## Critérios de qualidade
- Foco na textura certa.
- Sem tremido.
- Sem derretimento indesejado.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Clipe em 30 fps esticado para slow motion com engasgos.
- Resultado esperado: QA aponta frames duplicados e pede nova captação ou interpolação aprovada.

## Limitações
- Depende do equipamento do Sérgio; confirmar câmera e fps disponíveis.

## Agentes autorizados
- `film-director`
- `food-styling-sensory-director`
- `video-editor`
