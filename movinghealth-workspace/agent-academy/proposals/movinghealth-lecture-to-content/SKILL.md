---
name: movinghealth-lecture-to-content
description: "PROPOSTA INTERNA (não ativa). Transformar palestras autorizadas em banco de conteúdos sem distorcer falas. Use quando o pedido envolver palestra, aula, encontro gravado, cortes."
---

# movinghealth-lecture-to-content

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Transformar palestras autorizadas em banco de conteúdos sem distorcer falas.

## Gatilhos
palestra, aula, encontro gravado, cortes.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Confirmar autorização.
2. Transcrever localmente.
3. Mapear trechos com minutagem.
4. Propor cortes, frases e carrosséis.
5. Validação do palestrante.
6. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Banco de conteúdos de um encontro.

## Referências
- Skills de apoio instaladas: video-understanding, video-to-shorts-skill, content-recycling.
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
- Pendente para ativação: Gravações autorizadas.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
video-editor, scriptwriter
