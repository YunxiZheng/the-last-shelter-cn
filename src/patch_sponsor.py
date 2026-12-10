# -*- coding: utf-8 -*-
"""Repurpose the in-game 'More Games' button to open the HTML codex.

Patches ColonyCommon.SponsorLink.Navigate (method body 156): if the link is the
level-select 'More Games' sponsor link, call ExternalInterface.call("openCodex")
instead of navigating away.
"""
import os
import io
import subprocess
import sys

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
FFDEC = os.path.join(BASE, 'tools', 'ffdec', 'ffdec.jar')


def run(args):
    p = subprocess.run(args, cwd=BASE, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    if p.returncode != 0:
        print(p.stdout[-3000:])
        print(p.stderr[-3000:])
        raise SystemExit('ffdec failed')


src = sys.argv[1] if len(sys.argv) > 1 else 'web/game.swf'
dst = sys.argv[2] if len(sys.argv) > 2 else 'build/game_ei.swf'

cls = 'ColonyCommon.SponsorLink'
body = 156
tmp = os.path.join(BASE, 'build', '_pcode_sponsor')
os.makedirs(tmp, exist_ok=True)
run(['java', '-jar', FFDEC, '-format', 'script:pcode', '-selectclass', cls,
     '-export', 'script', tmp, src])
path = os.path.join(tmp, 'scripts', 'ColonyCommon', 'SponsorLink.pcode')
lines = io.open(path, encoding='utf-8').read().splitlines()

start = next(i for i, l in enumerate(lines) if 'trait method' in l and '"Navigate"' in l)
end = next(i for i in range(start, len(lines)) if 'end ; method' in lines[i])
block = lines[start:end + 1]

code_idx = next(i for i, l in enumerate(block) if l.strip() == 'code')
prepend = [
    '                        getlocal0',
    '                        getproperty QName(PrivateNamespace("*","53"),"m_name")',
    '                        pushstring "selectLevelMoreGames"',
    '                        equals',
    '                        iffalse codex_skip',
    '                        getlex QName(PackageNamespace("flash.external"),"ExternalInterface")',
    '                        pushstring "openCodex"',
    '                        callproperty QName(PackageNamespace(""),"call"), 1',
    '                        returnvoid',
    '                     codex_skip:',
]
block = block[:code_idx + 1] + prepend + block[code_idx + 1:]

out = os.path.join(BASE, 'patch', 'SponsorLink_Navigate_156.pcode')
io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(block) + '\n')
run(['java', '-jar', FFDEC, '-replace', src, dst, cls, 'patch/SponsorLink_Navigate_156.pcode', str(body)])
print('patched', cls, body, '->', dst)
