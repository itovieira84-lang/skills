"""Valida a estrutura do projeto VYVE Mercatto: skills, agentes e referências cruzadas.

Uso: python3 tests/validate_project.py  (a partir de vyve-mercatto/)
Sai com código 1 se houver erro. Skills referenciadas que vêm da conta (sincronizadas
em ~/.claude/skills) são aceitas quando existem lá; senão são listadas como aviso.
"""
import os, re, sys, pathlib
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SK, AG = ROOT/'.claude/skills', ROOT/'.claude/agents'
ACCOUNT_SKILLS = {'produtora-vyve', 'vyve-brand-dna', 'vyve-creative-quality-gate', 'vyve-creative-brief',
                  'skill-creator', 'pdf', 'xlsx', 'docx', 'pptx', 'motion-design', 'remotion-best-practices'}
SECTIONS = ['## Objetivo', '## Gatilhos', '## Procedimento', '## Referências profissionais', '## Exemplo',
            '## Critérios de qualidade', '## Testes', '## Limitações', '## Agentes autorizados']
errs, warns = [], []

def front(path):
    m = re.match(r'^---\n(.*?)\n---', path.read_text(), re.S)
    if not m: raise ValueError('sem frontmatter')
    return yaml.safe_load(m.group(1))

skills = {}
for d in sorted(p for p in SK.iterdir() if p.is_dir()):
    try:
        fm = front(d/'SKILL.md')
    except Exception as e:
        errs.append(f'{d.name}: {e}'); continue
    if fm.get('name') != d.name: errs.append(f'{d.name}: name difere da pasta')
    if not fm.get('description') or len(fm['description']) > 1024: errs.append(f'{d.name}: description ausente ou > 1024')
    skills[d.name] = (d/'SKILL.md').read_text()
    for link in re.findall(r'\]\(((?!https?:|#|mailto:)[^) ]+)\)', skills[d.name]):
        if not (d/link.split('#')[0]).exists(): warns.append(f'{d.name}: link interno quebrado {link}')

agents = {}
for f in sorted(AG.glob('*.md')):
    fm = front(f); agents[fm['name']] = fm
    if fm['name'] != f.stem: errs.append(f'{f.name}: name difere do arquivo')
    for s in fm.get('skills', []):
        if s not in skills and s not in ACCOUNT_SKILLS: errs.append(f'{f.name}: skill desconhecida {s}')

for name, text in skills.items():
    if not name.startswith('mercatto-'): continue
    for sec in SECTIONS:
        if sec not in text: errs.append(f'{name}: falta seção {sec}')
    for a in re.findall(r'^- `([a-z-]+)`$', text.split('## Agentes autorizados')[-1], re.M):
        if a not in agents: errs.append(f'{name}: agente inexistente {a}')

print(f'skills: {len(skills)} (mercatto-*: {sum(n.startswith("mercatto-") for n in skills)}), agentes: {len(agents)}')
for w in warns: print('AVISO', w)
for e in errs: print('ERRO', e)
sys.exit(1 if errs else 0)
