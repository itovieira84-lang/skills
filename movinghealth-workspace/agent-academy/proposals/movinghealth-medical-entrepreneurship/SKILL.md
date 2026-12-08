---
name: movinghealth-medical-entrepreneurship
description: "PROPOSTA INTERNA (não ativa). Produzir conteúdo sobre empreendedorismo médico com base em fontes verificáveis. Use quando o pedido envolver médico empresário, gestão, consultório como empresa."
---

# movinghealth-medical-entrepreneurship

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Produzir conteúdo sobre empreendedorismo médico com base em fontes verificáveis.

## Gatilhos
médico empresário, gestão, consultório como empresa.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Definir a tese.
2. Buscar fontes (SEBRAE, HBR, IBGE, CFM).
3. Separar opinião de dado.
4. Escrever com ressalvas adequadas.
5. Enviar à revisão de conformidade.
6. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Carrossel "Seu consultório é uma empresa?".

## Referências
- Skills de apoio instaladas: content-strategy, educational-content-and-how-to.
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
- Pendente para ativação: Teses aprovadas pela Moving Health.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
healthcare-business-strategist, content-strategist
