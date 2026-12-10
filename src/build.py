# -*- coding: utf-8 -*-
"""Build the localized + patched SWF."""
import os, io, json, subprocess, sys

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
FFDEC = os.path.join(BASE, 'tools', 'ffdec', 'ffdec.jar')
JAVA = 'java'

def run(args):
    print('>>', ' '.join(args[:8]), '...' if len(args) > 8 else '')
    p = subprocess.run(args, cwd=BASE, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if p.returncode != 0:
        print(p.stdout[-3000:])
        print(p.stderr[-3000:])
        raise SystemExit('ffdec failed: %s' % p.returncode)
    return p.stdout

def replace(src, dst, pairs):
    args = [JAVA, '-jar', FFDEC, '-replace', src, dst]
    for cid, path in pairs:
        args += [str(cid), path]
    out = run(args)
    print(out.strip().splitlines()[-1] if out.strip() else '(no output)')

work = os.path.join(BASE, 'build')
os.makedirs(work, exist_ok=True)

# 1. gameplay patch: independent turret targeting
step1 = os.path.join(work, 'cn_step1.swf')
p = subprocess.run([JAVA, '-jar', FFDEC, '-replace', 'src/original.swf', step1,
                    'ColonyCommon.WeaponBehaviour', 'patch/IsTargetVisible.pcode', '1137'],
                   cwd=BASE, capture_output=True, text=True, encoding='utf-8', errors='replace')
if p.returncode != 0:
    print(p.stdout[-2000:], p.stderr[-2000:])
    raise SystemExit('pcode patch failed')
print('pcode ok')

# 2. fonts
fonts = [(30, 'fonts/cjk-bold.ttf'), (174, 'fonts/cjk-bold.ttf'), (1404, 'fonts/cjk-bold.ttf'),
         (16, 'fonts/cjk-regular.ttf'), (1410, 'fonts/cjk-regular.ttf')]
step2 = os.path.join(work, 'cn_step2.swf')
replace(step1, step2, fonts)

# 3. texts
T = json.load(io.open(os.path.join(BASE, 'data', 'translation.json'), encoding='utf-8'))
pairs = [(int(k), 'texts_zh/%s.txt' % k) for k in sorted(T, key=int)]
step3 = os.path.join(work, 'game_cn_base.swf')
replace(step2, step3, pairs)

# 4. dynamic UI string literals (Mission / Go! / XP ...)
step4 = os.path.join(work, 'game_cn_ui.swf')
p = subprocess.run([sys.executable, os.path.join(BASE, 'src', 'patch_ui_strings.py'),
                    'build/game_cn_base.swf', 'build/game_cn_ui.swf'],
                   cwd=BASE, capture_output=True, text=True, encoding='utf-8', errors='replace')
if p.returncode != 0:
    print(p.stdout[-3000:]); print(p.stderr[-3000:])
    raise SystemExit('ui string patch failed')
print('ui strings ok')

# 5. research panel labels (lvl / XP)
step5 = os.path.join(work, 'game_cn_labels.swf')
p = subprocess.run([sys.executable, os.path.join(BASE, 'src', 'patch_research.py'),
                    'build/game_cn_ui.swf', 'build/game_cn_labels.swf'],
                   cwd=BASE, capture_output=True, text=True, encoding='utf-8', errors='replace')
if p.returncode != 0:
    print(p.stdout[-3000:]); print(p.stderr[-3000:])
    raise SystemExit('research patch failed')
print('research labels ok')

# 6. in-game "More Games" button -> HTML codex bridge
step6 = os.path.join(work, 'game_cn.swf')
p = subprocess.run([sys.executable, os.path.join(BASE, 'src', 'patch_sponsor.py'),
                    'build/game_cn_labels.swf', 'build/game_cn.swf'],
                   cwd=BASE, capture_output=True, text=True, encoding='utf-8', errors='replace')
if p.returncode != 0:
    print(p.stdout[-3000:]); print(p.stderr[-3000:])
    raise SystemExit('sponsor link patch failed')
print('codex button ok')

print('built', step6, os.path.getsize(step6))
