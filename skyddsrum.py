"""Bygger skyddsrum.txt (alla skyddsrum i södra Sverige) för kartan i appen.
1. Hämta https://inspire.mcf.se/nedladdning/filer/shape/Skyddsrum.zip (Myndigheten för civilt försvar)
2. Kör: python3 skyddsrum.py Skyddsrum.zip
3. Bygg en ny version med build.py, annars hämtar telefonerna inte de nya uppgifterna.
Läge i SWEREF 99 TM, meter. Allt söder om NORR tas med, som ett sammanhängande område. Välj aldrig ut
enskilda orter: repot är publikt och ska inte visa var hushållet bor."""
import json, struct, sys, zipfile
NORR = 6450000
z = zipfile.ZipFile(sys.argv[1])
def get(ext): return z.read(next(n for n in z.namelist() if n.lower().endswith(ext)))
b, s = get('.dbf'), get('.shp')
n, hl, rl = struct.unpack('<IHH', b[4:12])
F, o, p = {}, 32, 1
while b[o] != 13:
    F[b[o:o + 11].split(b'\0')[0].decode()] = (p, p + b[o + 16]); p += b[o + 16]; o += 32
def val(i, k):
    a, e = F[k]; r = hl + i * rl
    return b[r + a:r + e].decode('utf-8').strip()
R, o, i = {}, 100, 0
while o < len(s):
    l, = struct.unpack('>I', s[o + 4:o + 8]); t, = struct.unpack('<i', s[o + 8:o + 12])
    assert t in (1, 8, 11), f'Okänd geometri {t}'
    x, y = struct.unpack('<dd', s[o + 12:o + 28] if t in (1, 11) else s[o + 48:o + 64]); o += 8 + 2 * l
    if y < NORR:
        k = (round(x), round(y), val(i, 'additional').replace(';', ','), int(val(i, 'statusType') != 'Skyddsrum'))
        a = R.setdefault(k, [0, 0]); a[0] += int(float(val(i, 'numberOfOc') or 0)); a[1] += 1
    i += 1
assert i == n, 'Antalet lägen och rader stämmer inte'
d = val(0, 'beginLifes')
O = json.load(open('src/orter.json', encoding='utf-8'))
L = [json.dumps({'datum': f'{d[:4]}-{d[4:6]}-{d[6:]}', 'norr': NORR, 'antal': sum(a[1] for a in R.values()), 'orter': O}, ensure_ascii=False, separators=(',', ':'))]
# x;y;platser;namn;begränsning;antal (de två sista utelämnas när de är 0 och 1)
for (x, y, m, c), (pl, q) in sorted(R.items()):
    L.append(f'{x};{y};{pl};{m}' + (f';{c};{q}' if c or q > 1 else ''))
open('skyddsrum.txt', 'w', encoding='utf-8').write('\n'.join(L))
print(f'skyddsrum.txt: {sum(a[1] for a in R.values())} skyddsrum, {len(R)} rader, {d}')
