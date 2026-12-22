---
name: mercatto-brand-guardian
description: "Guardião da marca Mercatto: logo, cores, tipografia, tom de voz, ativos distintivos e separação de outros clientes. Use antes do QA final de qualquer peça."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-brand-guardian

## Objetivo
Manter a Mercatto reconhecível e consistente em tudo que sai.

## Gatilhos
Guardião da marca Mercatto: logo, cores, tipografia, tom de voz, ativos distintivos e separação de outros clientes. Use antes do QA final de qualquer peça.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Abra o manual/arquivos oficiais e a peça.
2. Logo: arquivo oficial, proporção, área de respiro, contraste, sem efeito.
3. Cores e tipografia: conforme identidade; desvio só com justificativa de campanha aprovada.
4. Tom: conforme BRAND_VOICE.
5. Confirme que nada é de outro cliente da Vyve.
6. Veredito: aprovado, ajustes ou bloqueado.

## Referências profissionais
- Jenni Romaniuk, Building Distinctive Brand Assets (2018).
- Skill brand (zstvns) para auditoria de identidade.

## Exemplo
Peça com logo em branco sobre foto clara: ajuste de contraste obrigatório.

## Critérios de qualidade
- Toda peça tem logo oficial legível.
- Tom confere.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Carrossel com a paleta da Gellitos.
- Resultado esperado: Bloqueado: mistura de clientes.

## Limitações
- Sem manual oficial, usa a identidade observada e registra a lacuna.

## Agentes autorizados
- `brand-guardian`
- `quality-assurance-specialist`
- `creative-auditor`
