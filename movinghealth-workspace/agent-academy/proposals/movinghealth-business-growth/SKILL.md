---
name: movinghealth-business-growth
description: "PROPOSTA INTERNA (não ativa). Conteúdos do módulo Crescimento: escala, inovação, liderança, parcerias. Use quando o pedido envolver crescimento, expansão, liderança, novos modelos."
---

# movinghealth-business-growth

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Conteúdos do módulo Crescimento: escala, inovação, liderança, parcerias.

## Gatilhos
crescimento, expansão, liderança, novos modelos.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Definir tese.
2. Buscar caso real autorizado ou referência.
3. Escrever sem promessa de resultado.
4. Revisão.
5. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Artigo "Crescer sem trabalhar mais horas".

## Referências
- Skills de apoio instaladas: marketing-ideas, storytelling-and-narrative.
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
- Pendente para ativação: Conteúdo oficial do módulo 06.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
healthcare-business-strategist
