---
name: mercatto-cup-design
description: "Design de copos de sorvete e açaí da Mercatto, incluindo o copo da campanha de verão. Use ao criar, revisar ou mockupar copos."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-cup-design

## Objetivo
Copos que funcionem na mão, na foto e na gráfica, carregando a campanha sem perder a marca.

## Gatilhos
Design de copos de sorvete e açaí da Mercatto, incluindo o copo da campanha de verão. Use ao criar, revisar ou mockupar copos.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Localize o projeto de copo existente (ex.: copo de verão) e confirme que é da Mercatto, não da Gellitos.
2. Obtenha do fornecedor a planificação (arco), capacidade, cores e área de impressão.
3. Teste a arte planificada e em mockup 3D: logo visível na mão direita e esquerda, sem cortar na emenda.
4. Verifique contraste com o produto dentro (açaí escuro, sorvete claro).
5. Prepare arquivo final com sangria, cores especiais e prova para aprovação.

## Referências profissionais
- Skill mockup-design (zstvns).
- Marianne Klimchuk, Packaging Design (2012).

## Exemplo
Copo de verão 300 ml: logo em 2 posições opostas para aparecer em qualquer pegada; frase 'Seu verão pede Mercatto' na faixa superior.

## Critérios de qualidade
- Arte na planificação certa.
- Logo legível em foto de celular.
- Aprovação registrada antes da gráfica.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): PDF 'COPO GELLITOS VERÃO' oferecido como base.
- Resultado esperado: Recusado: arquivo de outro cliente.

## Limitações
- Não altera arte já aprovada sem autorização.

## Agentes autorizados
- `packaging-pos-designer`
- `art-director`
- `brand-guardian`
