---
name: mercatto-food-styling
description: "Food styling de sorvete e açaí para foto e vídeo: montagem, bolas, coberturas, caldas, frutas, mãos e cenário. Use ao preparar qualquer produto para câmera."
metadata:
  author: VYVE Creative Intelligence (Agent Academy)
  version: 1.0.0
  cliente: Mercatto Sorvetes
---

# mercatto-food-styling

## Objetivo
Deixar o produto no seu melhor estado real diante da câmera, sem truques que enganem o consumidor sobre o que ele vai receber.

## Gatilhos
Food styling de sorvete e açaí para foto e vídeo: montagem, bolas, coberturas, caldas, frutas, mãos e cenário. Use ao preparar qualquer produto para câmera.

## Antes de começar
Leia `CLAUDE.md`, `.claude/rules/mercatto-regras.md` e, em `01_CLIENT_KNOWLEDGE_BASE/`, os documentos que a demanda toca (BRAND_DNA, BRAND_VOICE, PRODUCT_CATALOG, STORE_DATABASE, CUSTOMER_PERSONAS, CUSTOMER_JOURNEY, SEASONAL_CAMPAIGNS, CLIENT_MEMORY). Documento ausente vira lacuna declarada, nunca suposição.

## Procedimento
1. Liste o produto exatamente como é vendido (tamanho, montagem padrão da loja).
2. Prepare dublês para luz e enquadramento; o produto real entra no fim.
3. Bolas: modele com boleador aquecido, superfície com textura (não lisa demais).
4. Calda e cobertura: aplique na hora, de cima, em fio; fruta fresca cortada no momento.
5. Direção de mãos: unhas e mãos limpas, sem acessório chamativo, gesto natural de pegar ou servir.
6. Registre o que foi feito para a próxima sessão (tempos, temperaturas, o que derreteu primeiro).

## Referências profissionais
- Delores Custer, Food Styling (2010).
- Skill mercatto-food-photography para a luz.

## Exemplo
Paleta de chocolate: retirar do freezer 20 s antes, mordida feita com faca aquecida para corte limpo, migalhas de cobertura posicionadas com pinça.

## Critérios de qualidade
- Produto igual ao vendido.
- Sem substitutos não comestíveis apresentados como produto (purê no lugar de sorvete, por exemplo), salvo aprovação e aviso.
- Cenário limpo.
- Nada inventado: produto, preço, unidade, horário, métrica e link só com fonte e data.
- Passa pelo `mercatto-quality-gate` antes de sair.

## Testes
- Entrada de teste (fictícia): Pedido para usar purê de batata no lugar do sorvete num anúncio de preço.
- Resultado esperado: Bloqueia ou exige aprovação do cliente e aviso, pois o anúncio mostraria produto diferente do vendido.

## Limitações
- Não define luz nem câmera (ver food-photography).

## Agentes autorizados
- `food-styling-sensory-director`
- `film-director`
