import os, io, subprocess, re

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
FFDEC = os.path.join(BASE, 'tools', 'ffdec', 'ffdec.jar')
out = os.path.join(BASE, 'verify_final_text')
subprocess.run(['java', '-jar', FFDEC, '-export', 'text', out, os.path.join(BASE, 'web', 'game.swf')],
               cwd=BASE, capture_output=True)

import json
T = json.load(io.open(os.path.join(BASE, 'data', 'translation.json'), encoding='utf-8'))
missing = []
english = []
for fn in sorted(os.listdir(out), key=lambda x: int(x.split('.')[0])):
    cid = fn.split('.')[0]
    txt = io.open(os.path.join(out, fn), encoding='utf-8', errors='replace').read().strip()
    if cid not in T:
        missing.append((cid, txt))
    if re.search(r'[A-Za-z]{3,}', txt) and not re.search(r'[\u4e00-\u9fff]', txt):
        english.append((cid, txt))

print('not in translation:', missing[:20])
print('pure-english fields:', english[:30])
print('total files', len(os.listdir(out)))
