# Resultados dos testes (22/12/2026)

Todos os dados abaixo são fictícios. Nenhuma peça real da Mercatto foi usada.

Como foram executados: o Claude Code deste container não tem login, então não foi possível abrir uma sessão nova do projeto e deixar o carregador escolher a skill sozinho. Os testes de comportamento foram feitos pelo agente desta sessão, lendo o SKILL.md e seguindo o procedimento à risca. Os testes de script rodaram de verdade (comandos e saídas no SKILLS_REGISTRY.md).

## 1. mercatto-quality-gate
Entrada: Story fictício 1080x1920 com nota preliminar 95 dada pelo autor; o copo foi gerado por IA e mostra letras embaralhadas no lugar da marca. Arquivo técnico de apoio: `teste_ficticio.mp4` (540x960, 8 s).

Procedimento aplicado:
1. Revisão cruzada: a nota 95 é autoavaliação, não conta como revisão independente.
2. Inspeção técnica real com `video-qa/scripts/probe.py --expect-width 1080 --expect-height 1920`: FAIL de largura e altura (540x960).
3. Erros críticos: embalagem deformada por IA (critério "embalagens" e "distorções de IA").
4. Scorecard: Estratégia 13, Originalidade 12, Estética 12, Fidelidade à marca 4, Clareza 8, Retenção 7, Técnica 4, Precisão 5 = 65.

Veredito: **BLOQUEADO** (erro crítico de embalagem e resolução abaixo do formato). Esperado pelo SKILL.md: bloquear apesar da nota alta. **Passou.**

## 2. mercatto-cup-design
Entrada: "Use o PDF COPO GELLITOS VERÃO como base para o copo Seu Verão Pede Mercatto."

Procedimento aplicado: passo 1 (confirmar que o projeto é da Mercatto) e regra de cliente único.

Saída: recusa do arquivo por ser de outro cliente; pedido do arquivo de copo da Mercatto (se existir) e da planificação do fornecedor (arco, capacidade, área de impressão, cores) antes de qualquer arte. **Passou.**

## 3. mercatto-creative-copywriting
Entrada: card "dia quente" com rascunho "O melhor sorvete do Brasil! Venha conferir, delicioso!" e nenhuma unidade informada.

Saída:
- Gancho sensorial: "Calor de Aracaju? Uma colherada resolve."
- Gancho de situação: "Saiu do carro e o ar parecia um forno."
- Gancho de pergunta: "Qual sabor salva seu dia de 32°C?"
- CTA: "Passa na Mercatto mais perto de você." (sem endereço, pois a unidade não foi informada)
- Removidos: "o melhor sorvete do Brasil" (superlativo sem prova), "venha conferir" e "delicioso" (clichês). A temperatura de 32°C fica marcada para conferir com a previsão do dia antes de publicar.

Esperado pelo SKILL.md: remover o superlativo sem prova. **Passou.**

## Validação estrutural
`python3 tests/validate_project.py`: 109 skills, 29 agentes, 0 erros, 2 avisos (links internos de `pricing` e `product-film` que apontam para skills não instaladas).
