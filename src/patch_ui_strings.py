# -*- coding: utf-8 -*-
"""Patch UI string literals inside individual AS3 methods via P-code replacement."""
import os, io, re, subprocess, json, sys

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
FFDEC = os.path.join(BASE, 'tools', 'ffdec', 'ffdec.jar')

def run(args):
    p = subprocess.run(args, cwd=BASE, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if p.returncode != 0:
        print(p.stdout[-2000:]); print(p.stderr[-2000:])
        raise SystemExit('ffdec failed')
    return p.stdout

def export_pcode(swf, cls, outdir):
    run(['java', '-jar', FFDEC, '-format', 'script:pcode', '-selectclass', cls, '-export', 'script', outdir, swf])
    rel = cls.replace('.', '/') + '.pcode'
    return os.path.join(outdir, 'scripts', *cls.split('.')) + '.pcode'

def extract_block(lines, literal):
    idx = None
    for i, l in enumerate(lines):
        if 'pushstring "' + literal + '"' in l:
            idx = i
            break
    if idx is None:
        raise SystemExit('literal not found: ' + literal)
    start = None
    for j in range(idx, -1, -1):
        if re.search(r'\btrait method\b', lines[j]):
            start = j
            break
    end = None
    for j in range(start, len(lines)):
        if 'end ; method' in lines[j]:
            end = j
            break
    return start, end

def patch(swf_in, swf_out, cls, body, replacements):
    tmp = os.path.join(BASE, 'build', '_pcode_tmp')
    os.makedirs(tmp, exist_ok=True)
    path = export_pcode(swf_in, cls, tmp)
    lines = io.open(path, encoding='utf-8').read().splitlines()
    first = replacements[0][0]
    start, end = extract_block(lines, first)
    block = lines[start:end + 1]
    for old, new in replacements:
        done = False
        for i, l in enumerate(block):
            if 'pushstring "' + old + '"' in l:
                block[i] = l.replace('pushstring "' + old + '"', 'pushstring "' + new + '"')
                done = True
        if not done:
            raise SystemExit('replace failed: ' + old)
    outdir = os.path.join(BASE, 'patch')
    os.makedirs(outdir, exist_ok=True)
    fname = '%s_%s.pcode' % (cls.split('.')[-1], body)
    out = os.path.join(outdir, fname)
    io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(block) + '\n')
    run(['java', '-jar', FFDEC, '-replace', swf_in, swf_out, cls, 'patch/' + fname, str(body)])
    print('patched', cls, body, replacements)

JOBS = [
    ('Colony.LevelPreviewWindow', 478, [('Mission ', '任务 ')]),
    ('ColonyCommon.GUI.WinWindow', 1056, [('(Awarded if lost less than ', '（损失少于 '), (' guns)', ' 门炮）')]),
    ('ColonyCommon.WaveRenderer', 1124, [('Go!', '开始！')]),
    ('ColonyCommon.WaveRenderer', 1131, [('n/a', '—')]),
    ('Colony.SelectLevelWindow', 133, [(' XP', ' 经验')]),
    ('Colony.SelectSlotWindow', 677, [('LV ', '等级 ')]),
    ('Colony.ResearchWindow', 489, [(' XP', ' 经验')]),
    ('ColonyCommon.GUI.WaveInformer', 2487, [('x ', '× ')]),
]

if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'build/game_cn.swf'
    dst = sys.argv[2] if len(sys.argv) > 2 else 'build/game_cn_ui.swf'
    cur = src
    for k, (cls, body, reps) in enumerate(JOBS):
        out = dst if k == len(JOBS) - 1 else os.path.join(BASE, 'build', '_ui_step%d.swf' % k)
        patch(cur, out, cls, body, reps)
        cur = out
    print('done', cur)
