---
name: movinghealth-medical-positioning
description: "PROPOSTA INTERNA (não ativa). Orientar conteúdos do módulo Posicionamento (marca pessoal, autoridade, reputação) dentro das regras do CFM. Use quando o pedido envolver marca pessoal médica, autoridade, reputação."
---

# movinghealth-medical-positioning

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Orientar conteúdos do módulo Posicionamento (marca pessoal, autoridade, reputação) dentro das regras do CFM.

## Gatilhos
marca pessoal médica, autoridade, reputação.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Ler EXPERT_AUTHORITY_MAP.md.
2. Aplicar regras de publicidade médica.
3. Propor ângulos sem autopromoção proibida.
4. Revisão de conformidade.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Série "Os Seis Pilares — Posicionamento".

## Referências
- Skills de apoio instaladas: brand-profile, profile-optimization, voice-builder.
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
- Pendente para ativação: Conteúdo oficial do módulo 01.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
brand-strategist, medical-advertising-compliance-reviewer
