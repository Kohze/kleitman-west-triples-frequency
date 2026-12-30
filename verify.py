"""Verify the shipped source edition before regenerating numerical evidence."""
import hashlib
import json
from pathlib import Path
import re
if not __debug__:
    raise SystemExit("Enable assertions.")
base=Path(__file__).resolve().parent
def read(n):
    return (base/n).read_text(encoding="utf-8")
files={}
for row in read('SHA256SUMS').splitlines():
    digest,name=row.split('  ',1)
    f=(base/name).resolve()
    assert f.is_relative_to(base) and name not in files
    assert hashlib.sha256(f.read_bytes()).hexdigest()==digest,name
    files[name]=digest
paper=json.loads(read('paper.json'))
for key in ('pdf','tex'):
    f=paper[key]['path']
    assert files[f]==paper[key]['sha256'] and (base/f).stat().st_size==paper[key]['bytes']
text=read(paper['tex']['path'])
assert 'OpenAI Codex' in text and paper['release'] in text
log=read('evidence/lean.txt')
assert log.startswith('Lean (version 4.34.1') and 'Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612' in log
assert log.endswith('Exit status 0\n') and 'sorryAx' not in log
mods=paper['declarations']
assert sorted(re.findall(r'^replaying CubeReview\.(\w+)$',log,re.M))==sorted(mods)
for module,n in mods.items():
    f='lean/'+module+'.lean'
    assert files[f]+'  '+module+'.lean' in log
    assert len(re.findall(r'^#print axioms ',read(f),re.M))==n
    assert paper['repository']+'/blob/'+paper['version']+'/'+f in text
rows=[line for line in log.splitlines() if 'depends on axioms:' in line or 'does not depend on any axioms' in line]
assert len(rows)==sum(mods.values())
for line in rows:
    if 'depends on axioms:' in line:
        assert set(line.split('[')[1].split(']')[0].split(', '))<={'propext','Classical.choice','Quot.sound'}
for name in files:
    if name.startswith('evidence/') and name.endswith('.json'):
        assert json.loads(read(name))
print('Verified',len(files),'hashes and',len(rows),'recorded axiom reports in',len(mods),'modules.')
