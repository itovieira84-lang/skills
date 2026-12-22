---
name: mercatto-ai-video-production
description: "Produção de vídeo e imagem com IA para a Mercatto (Higgsfield, Kling, Runway, Veo, Flux, Ideogram, Nano Banana, Remotion), incluindo o vídeo de 24/12. Use ao planejar, escrever prompts ou revisar material gerado por IA."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-ai-video-production

## Objetivo
Usar IA em campanhas especiais sem deformar produto, embalagem ou logo.

## Gatilhos
Produção de vídeo e imagem com IA para a Mercatto (Higgsfield, Kling, Runway, Veo, Flux, Ideogram, Nano Banana, Remotion), incluindo o vídeo de 24/12. Use ao planejar, escrever prompts ou revisar material gerado por IA.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Confirme qual ferramenta está realmente disponível e autorizada e o custo antes de gerar.
2. Escreva o prompt com: conceito, produto, referência, cenário, luz, enquadramento, movimento, estética, cores, texturas, identidade, restrições, fidelidade da embalagem, resultado esperado.
3. Use foto oficial do produto/copo como referência; a logo entra depois, na edição, a partir do arquivo oficial.
4. Gere 1 ou 2 testes e compare lado a lado com o produto real antes do lote.
5. Revise frame a frame os momentos com produto, mãos, rostos e texto.
6. Passe pelo mercatto-quality-gate; distorção de produto ou logo é erro crítico.

## Referências profissionais
- Documentação de cada ferramenta (consultar a versão atual antes do uso).
- Skill ai-video (social-media-skills, não instalada; avaliar se a demanda crescer).

## Exemplo
Prompt (resumo): 'close de copo de açaí oficial Mercatto (foto de referência anexa), mesa de madeira clara, luz de fim de tarde, gotas de condensação, câmera aproxima devagar, sem texto, sem logo gerada'.

## Critérios de qualidade
- Embalagem idêntica à referência.
- Logo aplicada do arquivo oficial.
- Sem mãos ou rostos deformados.
- Custo aprovado antes.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Vídeo gerado com o copo mostrando letras embaralhadas da marca.
- Resultado esperado: Bloqueado: erro crítico de embalagem.

## Limitações
- Nenhuma ferramenta está integrada por padrão; confirmar acesso.
- IA não substitui produto real em anúncio de produto sem aviso.

## Agentes autorizados
- `film-director`
- `motion-designer`
- `video-editor`
- `quality-assurance-specialist`
