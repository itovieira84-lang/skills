---
name: movinghealth-brand-strategy
description: "PROPOSTA INTERNA (não ativa). Aplicar a plataforma de marca da Moving Health a qualquer decisão de posicionamento ou mensagem. Use quando o pedido envolver posicionamento, mensagem-chave, diferenciação, arquitetura de marca."
---

# movinghealth-brand-strategy

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Aplicar a plataforma de marca da Moving Health a qualquer decisão de posicionamento ou mensagem.

## Gatilhos
posicionamento, mensagem-chave, diferenciação, arquitetura de marca.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Ler BRAND_DNA.md e BRAND_VOICE.md.
2. Identificar público e momento da jornada.
3. Escolher a mensagem-chave aplicável.
4. Checar diferenciação frente a Moving Brasil e Med Education.
5. Registrar decisão em CLIENT_MEMORY.md.
6. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Definir a mensagem principal da página do Fellowship.

## Referências
- Skills de apoio instaladas: brand-strategy, brand, product-marketing.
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
- Pendente para ativação: BRAND_DNA.md validado pela Moving Health.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
brand-strategist, chief-creative-orchestrator
