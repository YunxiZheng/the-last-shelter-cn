import re, io, json

t = io.open('D:/deepseek harness workplace/last-shelter-mod/data/templates.xml', encoding='utf-8-sig').read()
blocks = re.findall(r'<template\b[\s\S]*?</template>', t)
out = []
for b in blocks:
    fn = re.search(r'friendlyName="([^"]+)"', b)
    if not fn:
        continue
    name = fn.group(1)
    props = dict(re.findall(r'<properties\b([^/>]*)/>', b)[0].split('=', 1) for _ in [0]) if False else None
    stats = {}
    for tag in re.findall(r'<properties\b([^/>]*)/>', b):
        for k, v in re.findall(r'([\w]+)="([^"]*)"', tag):
            stats.setdefault(k, []).append(v)
    out.append({'name': name, 'stats': stats, 'xml': b})

for e in out:
    if e['name'].startswith(('Enemy', 'FastWeapon', 'HeavyWeapon', 'RocketWeapon', 'MoneySource', 'FastBullet', 'HeavyBullet', 'RocketBullet')):
        print('=====', e['name'])
        print(e['xml'])
        print()

io.open('D:/deepseek harness workplace/last-shelter-mod/data/templates.json', 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1))
