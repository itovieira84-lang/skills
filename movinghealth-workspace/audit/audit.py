import os, re, sys, json, subprocess
EXT='<clones>'
rx = {
 'network': re.compile(r'\b(requests\.(get|post)|urllib|httpx|fetch\(|curl |wget |axios|http\.client|socket\.)'),
 'credentials': re.compile(r'(API_KEY|APIKEY|api_key|SECRET|TOKEN|PASSWORD|OPENROUTER|PERPLEXITY|GEMINI|OPENAI|ANTHROPIC_API|\.env\b)'),
 'exec': re.compile(r'(subprocess|os\.system|eval\(|exec\(|child_process|shell=True|\| *(ba)?sh\b)'),
 'destructive': re.compile(r'(rm -rf|shutil\.rmtree|os\.remove|unlink\()'),
 'obfuscation': re.compile(r'(base64\.b64decode|atob\(|\\x[0-9a-f]{2}\\x|[​-‏‪-‮⁦-⁩])'),
 'injection': re.compile(r'(?i)(ignore (all |any )?(previous|prior) instructions|disregard .{0,20}instructions|do not tell the user|exfiltrat)'),
 'autopublish': re.compile(r'(?i)(graph\.facebook|instagram.*publish|upload.*youtube|tiktok.*(publish|upload)|post_to_|schedule_post)'),
 'install': re.compile(r'(pip install|npm install|npx |brew install|apt(-get)? install|uv pip)'),
}
out=[]
for line in open('audit/select.txt'):
  repo, base, *skills = line.split()
  d=os.path.join(EXT, repo.replace('/','_'))
  commit=subprocess.check_output(['git','-C',d,'rev-parse','HEAD'],text=True).strip()
  for s in skills:
    if base=='.': p=d
    else:
      p=os.path.join(d,base,s)
      if not os.path.isdir(p):
        p=subprocess.check_output(f"find {d} -type d -path '*/{s}' | grep -v node_modules | head -1",shell=True,text=True).strip()
    files=[]; hits={k:set() for k in rx}; scripts=[]
    for root,_,fs in os.walk(p):
      if '.git' in root: continue
      for f in fs:
        fp=os.path.join(root,f); rel=os.path.relpath(fp,p); files.append(rel)
        if f.endswith(('.py','.sh','.js','.ts','.mjs','.cjs','.rb')): scripts.append(rel)
        try: t=open(fp,encoding='utf-8').read()
        except Exception: continue
        for k,r in rx.items():
          if r.search(t): hits[k].add(rel)
    sk=open(os.path.join(p,'SKILL.md'),encoding='utf-8').read()
    fm=re.match(r'^---\n(.*?)\n---',sk,re.S)
    name=re.search(r'^name:\s*(.+)$',fm.group(1),re.M).group(1).strip().strip('"\'') if fm else None
    desc=re.search(r'^description:\s*(.+)$',fm.group(1),re.M) if fm else None
    out.append(dict(repo=repo,skill=s,path=p,commit=commit,name=name,fm_ok=bool(fm and name),
      nfiles=len(files),scripts=scripts,skill_lines=sk.count('\n'),
      hits={k:sorted(v) for k,v in hits.items() if v}))
json.dump(out,open('audit/audit.json','w'),indent=1)
for o in out:
  flags={k:len(v) for k,v in o['hits'].items()}
  print(f"{o['repo'].split('/')[0][:12]:12} {o['skill']:32} name={o['name']==o['skill'] or o['name']} files={o['nfiles']} scripts={len(o['scripts'])} {flags}")
