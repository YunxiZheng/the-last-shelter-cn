import os, re, io, json

base = 'D:/deepseek harness workplace/last-shelter-mod'
fmt = os.path.join(base, 'fmt_texts')
out = []
for fn in sorted(os.listdir(fmt), key=lambda x: int(x.split('.')[0])):
    p = os.path.join(fmt, fn)
    raw = io.open(p, encoding='utf-8', errors='replace').read()
    m = re.match(r'\[([\s\S]*?)\]\s*([\s\S]*)$', raw)
    if not m:
        continue
    meta = {}
    for line in m.group(1).splitlines():
        parts = line.strip().split(' ', 1)
        if len(parts) == 2:
            meta[parts[0]] = parts[1]
    out.append({
        'id': int(fn.split('.')[0]),
        'font': int(meta.get('font', 0)),
        'height': int(meta.get('height', 0)),
        'align': meta.get('align', ''),
        'color': meta.get('color', ''),
        'text': m.group(2).rstrip('\n'),
    })
io.open(os.path.join(base, 'data', 'texts.json'), 'w', encoding='utf-8').write(
    json.dumps(out, ensure_ascii=False, indent=1))
print(len(out))
from collections import Counter
print(Counter(x['font'] for x in out))
for x in out:
    if x['id'] in (61, 64, 68, 71, 293, 295):
        print(x['id'], x['font'], x['height'], repr(x['text']))
