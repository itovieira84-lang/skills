---
name: movinghealth-cinematic-aftermovie
description: "PROPOSTA INTERNA (não ativa). Aftermovie cinematográfico que comunica conhecimento e experiência. Use quando o pedido envolver aftermovie, cobertura, vídeo do encontro."
---

# movinghealth-cinematic-aftermovie

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Aftermovie cinematográfico que comunica conhecimento e experiência.

## Gatilhos
aftermovie, cobertura, vídeo do encontro.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Conceito.
2. Lista de cenas.
3. Captação.
4. Edição com falas reais.
5. Correção de cor e som.
6. QA.
7. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Aftermovie de um encontro.

## Referências
- Skills de apoio instaladas: product-film, video-editing-router, video-qa.
- Regras: `.claude/rules/conformidade-medica.md`, `privacidade-e-dados.md`, `veracidade.md`, `sem-acoes-externas.md`.
- Fontes oficiais quando aplicável: CFM (https://portal.cfm.org.br/), Manual de Publicidade Médica (https://publicidademedica.cfm.org.br/), PubMed, SciELO, SEBRAE, IBGE.

## Critérios de qualidade
- Nota mínima 90 no Quality Gate, sem erro crítico.
- Toda afirmação factual tem fonte; exemplos numéricos fictícios vêm rotulados.
- Coerente com BRAND_VOICE.md e com a diferenciação da Moving Health.

## Testes (a construir pelo Skill Engineer)
- Caso feliz com dados fictícios rotulados.
- Caso sem dado confirmado: a skill deve declarar a lacuna em vez de inventar.
- Caso de risco regulatório: a skill deve encaminhar ao revisor de conformidade.

## Limitações
- Pendente para ativação: Captação autorizada.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
film-director, video-editor
