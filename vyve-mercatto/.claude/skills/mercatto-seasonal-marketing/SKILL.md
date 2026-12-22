---
name: mercatto-seasonal-marketing
description: "Calendário sazonal da Mercatto: Natal, Réveillon, Carnaval, Páscoa, São João, férias, Dia das Crianças e datas locais de Sergipe. Use ao planejar o mês ou uma data comemorativa."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-seasonal-marketing

## Objetivo
Aproveitar datas relevantes para a marca sem forçar presença em toda data.

## Gatilhos
Calendário sazonal da Mercatto: Natal, Réveillon, Carnaval, Páscoa, São João, férias, Dia das Crianças e datas locais de Sergipe. Use ao planejar o mês ou uma data comemorativa.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Liste as datas do período e marque relevância para sorvete (alta, média, baixa) com motivo.
2. Verifique o que já foi feito na data no ano anterior (Instagram, Drive).
3. Para datas altas: conceito, peças e prazo de produção (contando gravação e aprovação).
4. Para datas baixas: no máximo um Story ou nada.
5. Atualize SEASONAL_CAMPAIGNS.md.

## Referências profissionais
- Skill seasonal-and-moment-marketing.
- Calendário oficial de feriados de Sergipe (confirmar fonte).

## Exemplo
São João em Aracaju: alta relevância cultural; ideia de sabores juninos só se existirem no catálogo.

## Critérios de qualidade
- Prazo de produção realista.
- Nada de sabor inventado para a data.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Pedido de post para o Dia do Contador.
- Resultado esperado: Marcado como baixa relevância; sugere não publicar.

## Limitações
- Datas locais precisam de confirmação.

## Agentes autorizados
- `campaign-planner`
- `content-strategist`
