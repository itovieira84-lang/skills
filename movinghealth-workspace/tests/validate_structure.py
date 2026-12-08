"""Valida o frontmatter das skills instaladas, das propostas e dos agentes."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def frontmatter(path):
    """Devolve o bloco YAML inicial do arquivo, ou None."""
    m = re.match(r"^---\n(.*?)\n---", path.read_text(encoding="utf-8"), re.S)
    return m.group(1) if m else None


def field(fm, key):
    """Lê um campo de uma linha do frontmatter."""
    m = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
    return m.group(1).strip().strip("\"'") if m else None


for base in (ROOT / ".claude/skills", ROOT / "agent-academy/proposals"):
    for d in sorted(p for p in base.iterdir() if p.is_dir()):
        sk = d / "SKILL.md"
        if not sk.exists():
            errors.append(f"{d.name}: sem SKILL.md")
            continue
        fm = frontmatter(sk)
        if not fm:
            errors.append(f"{d.name}: sem frontmatter")
            continue
        name, desc = field(fm, "name"), field(fm, "description")
        if name != d.name:
            errors.append(f"{d.name}: name '{name}' difere da pasta")
        if not desc or len(desc) > 1024:
            errors.append(f"{d.name}: description ausente ou > 1024")
        if base.name == "skills" and not (d / "UPSTREAM.md").exists():
            errors.append(f"{d.name}: sem UPSTREAM.md")

agents = sorted((ROOT / ".claude/agents").glob("*.md"))
for a in agents:
    fm = frontmatter(a)
    if not fm or field(fm, "name") != a.stem or not field(fm, "description"):
        errors.append(f"agente {a.name}: frontmatter inválido")

n_sk = len(list((ROOT / ".claude/skills").iterdir()))
n_pr = len(list((ROOT / "agent-academy/proposals").iterdir()))
print(f"skills instaladas: {n_sk}, propostas: {n_pr}, agentes: {len(agents)}")
if len(agents) != 34:
    errors.append(f"esperados 34 agentes, encontrados {len(agents)}")
for e in errors:
    print("ERRO", e)
sys.exit(1 if errors else 0)
