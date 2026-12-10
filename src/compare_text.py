import os, io, json

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
T = json.load(io.open(os.path.join(BASE, 'data', 'translation.json'), encoding='utf-8'))
out = os.path.join(BASE, 'verify_final_text')
bad = []
for cid, want in T.items():
    p = os.path.join(out, cid + '.txt')
    got = io.open(p, encoding='utf-8', errors='replace').read().replace('\r', '').strip('\n')
    if got != want.replace('\r', ''):
        bad.append((cid, want, got))
print('mismatches', len(bad))
for b in bad[:10]:
    print(ascii(b))
