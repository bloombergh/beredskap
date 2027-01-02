"""Bygger index.html från src/ och höjer cacheversionen i sw.js.
Kör: python3 build.py 7   (siffran blir appens version)"""
import json, re, sys
v = sys.argv[1] if len(sys.argv) > 1 else None
t = open('src/app.html', encoding='utf-8').read()
SC = json.load(open('src/scenarier.json', encoding='utf-8'))['SC']
A = json.load(open('src/handbok.json', encoding='utf-8'))['A']
ids = [a['id'] for a in A]
assert len(ids) == len(set(ids)), 'Dubbla artikel-id'
for s in SC:  # avbockningar sparas på punktens id (fält 5)
    pid = [x[4] for f in s['f'] for x in f[1]]
    assert all(pid) and len(pid) == len(set(pid)), f"Punkter i {s['id']} saknar id eller har samma id"
PL = json.load(open('src/plan.json', encoding='utf-8'))
for f in PL['PL']:
    pid = [x[4] for x in f['p']]
    assert len(pid) == len(set(pid)), f"Punkter i {f['t']} har samma id"
    for x in f['p']: assert not x[2] or x[2] in ids, f'Okänd länk {x[2]}'
HP = json.load(open('src/strom.json', encoding='utf-8'))  # huvudplanen vid strömavbrott
for n, L in [(k, HP[k]) for k in ('HF', 'HT', 'HU')] + [(f['t'], f['p']) for f in HP['HK'] + HP['HL']]:
    pid = [x[4] for x in L]
    assert len(pid) == len(set(pid)), f'Punkter i {n} har samma id'
    for x in L: assert not x[2] or x[2] in ids, f'Okänd länk {x[2]}'
for x in HP['HB']: assert x.get('l', ids[0]) in ids, f"Okänd länk i {x['t']}"
PL.update(HP)
PL.update(json.load(open('src/laga.json', encoding='utf-8')))  # matlagningsplanen
PL.update(json.load(open('src/storhandla.json', encoding='utf-8')))  # storhandling inför kris
t = t.replace('/*DATA*/', ''.join(f'const {k}=' + json.dumps(v, ensure_ascii=False) + ';\n' for k, v in PL.items()) + 'const SC=' + json.dumps(SC, ensure_ascii=False) + ';\nconst A=' + json.dumps(A, ensure_ascii=False) + ';')
t = t.replace('/*FIND*/', open('src/find.js', encoding='utf-8').read())
if v:
    t = re.sub(r"VER='Version \d+'", f"VER='Version {v}'", t)
    sw = open('sw.js', encoding='utf-8').read()
    open('sw.js', 'w', encoding='utf-8').write(re.sub(r"hemberedskap-\d+", f"hemberedskap-{v}", sw))
open('index.html', 'w', encoding='utf-8').write(t)
print('index.html byggd', f'(version {v})' if v else '')
