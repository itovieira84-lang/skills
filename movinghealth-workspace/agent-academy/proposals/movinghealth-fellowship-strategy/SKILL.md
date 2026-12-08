---
name: movinghealth-fellowship-strategy
description: "PROPOSTA INTERNA (não ativa). Planejar comunicação e evolução do Fellowship e dos seis pilares (posicionamento, marketing, vendas, financeiro, operação, crescimento). Use quando o pedido envolver Fellowship, módulos, seis pilares, turma."
---

# movinghealth-fellowship-strategy

> Status: **proposta de desenvolvimento interno** da Agent Academy (VYVE). Não é um repositório externo e não está ativa em `.claude/skills/`. Só deve ser promovida depois de preenchida com conteúdo real validado pela Moving Health e aprovada pelo Skill Auditor.

## Objetivo
Planejar comunicação e evolução do Fellowship e dos seis pilares (posicionamento, marketing, vendas, financeiro, operação, crescimento).

## Gatilhos
Fellowship, módulos, seis pilares, turma.

## Procedimento
0. Ler a base do cliente em `MOVING HEALTH/03_CLIENT_KNOWLEDGE_BASE/` e as regras em `.claude/rules/`.
1. Ler FELLOWSHIP_METHODOLOGY.md.
2. Confirmar estrutura vigente dos módulos e cronograma.
3. Mapear a mensagem de cada módulo.
4. Ligar cada módulo a uma campanha editorial.
5. Validar com Executive Education Strategist.
6. Passar pelo VYVE Quality Gate (`QUALITY_GATE.md`).

## Exemplo de uso
Plano de comunicação do módulo Financeiro.

## Referências
- Skills de apoio instaladas: marketing-plan, launch, educational-content-and-how-to.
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
- Pendente para ativação: Estrutura oficial dos módulos, cronograma e especialistas confirmados.
- Não substitui aprovação humana qualificada (médica, jurídica, contábil ou financeira).

## Agentes autorizados
fellowship-growth-strategist, executive-education-strategist
