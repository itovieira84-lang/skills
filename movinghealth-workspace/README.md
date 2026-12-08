# movinghealth-workspace

Workspace do Claude Code para a operação VYVE / Moving Health. Abra o Claude Code **dentro desta pasta** para que `CLAUDE.md`, `.claude/agents`, `.claude/skills` e `.claude/rules` sejam carregados.

```bash
cd movinghealth-workspace
claude            # depois: /agents para ver os 34 especialistas
bash tests/run_functional_tests.sh   # testes com dados fictícios (python3, pandas, ffmpeg, Pillow)
```

- `SKILLS_REGISTRY.md`: o que foi encontrado, auditado, instalado, testado e o que ficou pendente.
- `AGENTS_ROSTER.md`: os 34 especialistas e suas skills.
- `QUALITY_GATE.md`: controle de qualidade.
- `THIRD_PARTY_NOTICES.md`: licenças das skills de terceiros.
- `audit/`: script e resultado bruto da varredura estática.
