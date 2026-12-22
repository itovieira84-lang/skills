---
name: mercatto-quality-gate
description: "VYVE Quality Gate aplicado à Mercatto: 12 etapas de revisão, scorecard de 100 pontos e erros críticos. Use antes de enviar qualquer peça ao Ítalo ou ao cliente."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-quality-gate

## Objetivo
Nenhuma peça da Mercatto sai com erro de informação, de marca, de produto ou técnico.

## Gatilhos
VYVE Quality Gate aplicado à Mercatto: 12 etapas de revisão, scorecard de 100 pontos e erros críticos. Use antes de enviar qualquer peça ao Ítalo ou ao cliente.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Confirme que existe autorrevisão e revisão cruzada (quem fez não aprova).
2. Inspecione o arquivo final de verdade: vídeo frame a frame nos momentos-chave (video-understanding, video-qa), imagem em 100% e no celular.
3. Etapas: identidade visual, logomarca, embalagens, produtos, ortografia, informações comerciais, preços e condições, validação técnica (resolução, áudio -14 LUFS em redes, legendas, áreas seguras), auditoria criativa, aprovação final.
4. Verifique também: sabores, texturas, ingredientes, cores, proporções, distorções de IA, pessoas, direitos autorais e de imagem.
5. Pontue com a régua da vyve-creative-quality-gate (Estratégia 15, Originalidade 15, Estética 15, Fidelidade à marca 15, Clareza 10, Retenção/conversão 10, Técnica 10, Precisão 10).
6. Veredito: 90+ sem erro crítico = aprovação interna; qualquer erro crítico = bloqueado.
7. Declare o que não foi possível inspecionar.

## Referências profissionais
- Skill vyve-creative-quality-gate (conta).
- EBU R128 e recomendações de loudness para redes.
- Skills video-qa, platform-specs-and-validation.

## Exemplo
Reels com 92 pontos e preço sem aprovação na legenda: BLOQUEADO.

## Critérios de qualidade
- Arquivo final inspecionado, não só o roteiro.
- Nota justificada por critério.
- Críticos listados primeiro.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Story com nota 95 e copo deformado por IA.
- Resultado esperado: Bloqueado apesar da nota.

## Limitações
- Não substitui a aprovação do cliente.

## Agentes autorizados
- `quality-assurance-specialist`
- `brand-guardian`
- `creative-auditor`
- `chief-creative-orchestrator`
