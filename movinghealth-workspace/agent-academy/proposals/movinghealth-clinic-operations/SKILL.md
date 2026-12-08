---
name: movinghealth-clinic-operations
description: "PROPOSTA INTERNA (não ativa). Conteúdos do módulo Operação: processos, equipes, produtividade, tecnologia. Use quando o pedido envolver processos, gestão de clínica, eficiência operacional."
---

# movinghealth-clinic-operations

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Conteúdos do módulo Operação: processos, equipes, produtividade, tecnologia.

## Gatilhos
processos, gestão de clínica, eficiência operacional.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Escolher o processo.
2. Descrever método passo a passo.
3. Citar fonte ou especialista.
4. Revisão.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Checklist "Sua clínica depende só de você?".

## Referências
- Skills de apoio instaladas: educational-content-and-how-to.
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
- Pendente para ativação: Conteúdo oficial do módulo 05.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
healthcare-business-strategist
