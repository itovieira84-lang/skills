---
name: movinghealth-healthcare-sales
description: "PROPOSTA INTERNA (não ativa). Apoiar conteúdo e materiais do módulo Vendas: comunicação comercial responsável e experiência do paciente. Use quando o pedido envolver vendas na saúde, atendimento, conversão de pacientes."
---

# movinghealth-healthcare-sales

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Apoiar conteúdo e materiais do módulo Vendas: comunicação comercial responsável e experiência do paciente.

## Gatilhos
vendas na saúde, atendimento, conversão de pacientes.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Definir a situação de atendimento.
2. Escrever abordagem responsável.
3. Evitar pressão comercial ou promessas.
4. Revisão de conformidade.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Guia "Jornada de contratação do paciente".

## Referências
- Skills de apoio instaladas: sales-enablement, copywriting.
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
- Pendente para ativação: Conteúdo oficial do módulo 03.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
high-ticket-sales-strategist, medical-advertising-compliance-reviewer
