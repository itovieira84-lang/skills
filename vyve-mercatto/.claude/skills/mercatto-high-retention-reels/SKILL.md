---
name: mercatto-high-retention-reels
description: "Reels e TikToks de alta retenção para a Mercatto: gancho, ritmo, ciclo, texto na tela e CTA. Use ao roteirizar ou revisar vídeos curtos para redes."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-high-retention-reels

## Objetivo
Reter até o fim e gerar compartilhamento, sem perder a qualidade gastronômica.

## Gatilhos
Reels e TikToks de alta retenção para a Mercatto: gancho, ritmo, ciclo, texto na tela e CTA. Use ao roteirizar ou revisar vídeos curtos para redes.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Defina o tipo: sensorial, humor, bastidor, pergunta, lista.
2. Gancho em 0-1,5 s: imagem forte do produto ou situação reconhecível; texto na tela curto.
3. Ritmo: troca de informação a cada 1-2 s em humor; em sensorial, plano contemplativo com som pode durar mais.
4. Final que convida a rever ou comentar.
5. Use áreas seguras (texto fora dos 250 px do topo e 340 px da base em 1080x1920).
6. Depois de publicado, compare retenção com peças equivalentes.

## Referências profissionais
- Skills reels-script, short-form-video-script, hook-writer, viral-reverse-engineering.
- TikTok Creative Center: https://ads.tiktok.com/business/creativecenter/

## Exemplo
Reels 'Qual é o seu sabor?': 0-1 s três copos lado a lado; perguntas rápidas; última cena volta à primeira (loop).

## Critérios de qualidade
- Gancho no primeiro segundo.
- Texto dentro da área segura.
- Duração justificada.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Comercial sensorial cortado em ritmo de vídeo falado.
- Resultado esperado: Alerta: método de corte de fala não se aplica a comercial gastronômico.

## Limitações
- Retenção real só se mede depois de publicar.

## Agentes autorizados
- `scriptwriter`
- `video-editor`
- `content-strategist`
