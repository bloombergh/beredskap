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
t = t.replace('/*DATA*/', 'const SC=' + json.dumps(SC, ensure_ascii=False) + ';\nconst A=' + json.dumps(A, ensure_ascii=False) + ';')
t = t.replace('/*FIND*/', open('src/find.js', encoding='utf-8').read())
if v:
    t = re.sub(r"VER='Version \d+'", f"VER='Version {v}'", t)
    sw = open('sw.js', encoding='utf-8').read()
    open('sw.js', 'w', encoding='utf-8').write(re.sub(r"hemberedskap-\d+", f"hemberedskap-{v}", sw))
open('index.html', 'w', encoding='utf-8').write(t)
print('index.html byggd', f'(version {v})' if v else '')
