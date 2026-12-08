---
name: movinghealth-educational-reels
description: "PROPOSTA INTERNA (não ativa). Roteirizar Reels educativos de negócios na saúde. Use quando o pedido envolver reel educativo, vídeo curto."
---

# movinghealth-educational-reels

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Roteirizar Reels educativos de negócios na saúde.

## Gatilhos
reel educativo, vídeo curto.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Definir tese.
2. Gancho.
3. Roteiro com texto de tela.
4. Fonte.
5. Revisão.
6. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Reel "A faculdade preparou você para gerir uma empresa?".

## Referências
- Skills de apoio instaladas: reels-script, short-form-video-script, hook-writer.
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
- Pendente para ativação: Nenhuma.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
scriptwriter
