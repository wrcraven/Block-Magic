"""Verify design package integrity and arithmetic fixtures; not a game test suite."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent

def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))

required = ['README.md', 'CLAUDE.md', 'GAME_SPECIFICATION.md', 'WORLD_BIBLE.md', 'START_HERE_PROMPT.md', 'REFERENCES.md', 'reference/ORIGINAL_RPG_SPECIFICATION.md']
required += ['design/'+x+'.md' for x in ['CONSTRUCTION','LEARNING_ENGINE','NARRATIVE','TRANSMEDIA','VERTICAL_SLICE','TECHNICAL_ARCHITECTURE','EXPERIENCE','QUALITY_AND_SAFETY']]
required += ['planning/'+x+'.md' for x in ['STATUS','DECISIONS','ROADMAP']]
required += ['.claude/skills/'+x+'/SKILL.md' for x in ['implement-milestone','author-quest','review-learning','review-release']]
for name in required:
    assert (ROOT/name).is_file() and (ROOT/name).stat().st_size > 0, name
for name, expected in load('content/SOURCE_HASHES.json').items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == expected, f'Source changed: {name}'
raw = load('content/STARTER_SKILLS.json')['skills']
skills = {s['id']:s for s in raw}
assert len(raw)==len(skills)
visited, active = set(), set()
def visit(k):
    assert k in skills and k not in active, f'Missing prerequisite or cycle: {k}'
    if k in visited: return
    active.add(k)
    for pre in skills[k]['prerequisites']: visit(pre)
    active.remove(k); visited.add(k)
for k in skills: visit(k)
fixture = load('content/SLICE_CONTRACT.json')
b,w,e = (fixture[x] for x in ['bridge','wheel','encounter'])
assert len(b['components']) == 12
assert len({tuple(c['offset']) for c in b['components']})==12
assert len({c['id'] for c in b['components']})==12
assert all(0<=v<d for c in b['components'] for v,d in zip(c['offset'],b['dimensions']))
assert [v['answer'] for v in b['variants']]==[12,12,12,4,[4,8]]
assert sum(b['energy_configuration'])==b['source_energy']==12
assert b['energy_configuration'][1]==2*b['energy_configuration'][0]
assert sum(w['branches'])==w['source_energy']==12 and len(set(w['branches']))==1
assert [v['answer'] for v in w['variants']]==[12,12,4,4,[4,4,4]]
for obj in [b,w]:
    assert all(v['skill_id'] in skills for v in obj['variants'])
vit,energy,res,dist=(e[k] for k in ['vitality','energy','reservoir','disturbance'])
for a in e['golden_actions']:
    assert vit>0 and dist>0
    if a=='stabilize':
        assert energy>=e['stabilize_cost']
        energy-=e['stabilize_cost']; dist=max(0,dist-e['stabilize_reduction'])
    elif a=='calibrate':
        n=min(e['calibrate_max_transfer'],e['max_energy']-energy,res); assert n>0
        energy+=n; res-=n
    else: raise AssertionError(a)
    if dist>0: vit-=e['pulse_damage']
assert dict(vitality=vit,energy=energy,reservoir=res,disturbance=dist)==e['golden_result']
assert sum(fixture[k]['reward_xp'] for k in ['bridge','wheel','encounter','habitat'])==fixture['expected_total_xp']==160
print(f'PASS: {len(required)} required Markdown files, 2 source hashes, {len(skills)} acyclic starter skills, 12 unique bridge components, energy conservation, encounter golden path and 160 XP total.')
print('Design fixtures only: no game runtime, curriculum efficacy, Claude Code execution or device compatibility tested.')
