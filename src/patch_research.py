# -*- coding: utf-8 -*-
import os, io, subprocess, sys

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
FFDEC = os.path.join(BASE, 'tools', 'ffdec', 'ffdec.jar')


def run(args):
    p = subprocess.run(args, cwd=BASE, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    if p.returncode != 0:
        print(p.stdout[-2000:])
        print(p.stderr[-2000:])
        raise SystemExit('ffdec failed')


src = sys.argv[1] if len(sys.argv) > 1 else 'build/game_cn.swf'
dst = sys.argv[2] if len(sys.argv) > 2 else 'build/game_cn2.swf'
cls = 'Colony.ResearchWindow'
body = 495  # RenderResearch

tmp = os.path.join(BASE, 'build', '_pcode_research')
os.makedirs(tmp, exist_ok=True)
run(['java', '-jar', FFDEC, '-format', 'script:pcode', '-selectclass', cls,
     '-export', 'script', tmp, src])
path = os.path.join(tmp, 'scripts', 'Colony', 'ResearchWindow.pcode')
lines = io.open(path, encoding='utf-8').read().splitlines()

idx = next(i for i, l in enumerate(lines) if 'pushstring "lvl "' in l)
start = next(j for j in range(idx, -1, -1) if 'trait method' in lines[j])
end = next(j for j in range(start, len(lines)) if 'end ; method' in lines[j])
block = lines[start:end + 1]
for i, l in enumerate(block):
    l = l.replace('pushstring "lvl "', 'pushstring "\u7b49\u7ea7 "')
    l = l.replace('pushstring " XP"', 'pushstring " \u7ecf\u9a8c"')
    block[i] = l

out = os.path.join(BASE, 'patch', 'ResearchWindow_495.pcode')
io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(block) + '\n')
run(['java', '-jar', FFDEC, '-replace', src, dst, cls,
     'patch/ResearchWindow_495.pcode', str(body)])
print('patched', cls, body, '->', dst)
