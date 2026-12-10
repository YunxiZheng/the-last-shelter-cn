# -*- coding: utf-8 -*-
import os, io, json, glob
from PIL import Image

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
RAW = os.path.join(BASE, 'web', 'assets', 'units_raw')
OUT = os.path.join(BASE, 'web', 'assets', 'units')
os.makedirs(OUT, exist_ok=True)

# raw folder prefix -> output name
MAP = {
    'DefineSprite_1235_': 'fast1', 'DefineSprite_1218_': 'fast2', 'DefineSprite_1215_': 'fast3',
    'DefineSprite_1225_': 'heavy1', 'DefineSprite_791_': 'heavy2', 'DefineSprite_799_': 'heavy3',
    'DefineSprite_1210_': 'rocket1', 'DefineSprite_667_': 'rocket2', 'DefineSprite_748_': 'rocket3',
    'DefineSprite_565_': 'miner1', 'DefineSprite_629_': 'miner2', 'DefineSprite_639_': 'miner3',
    'DefineSprite_914_': 'e1', 'DefineSprite_930_': 'e2', 'DefineSprite_980_': 'e3',
    'DefineSprite_1000_': 'e4', 'DefineSprite_994_': 'e5', 'DefineSprite_906_': 'e6',
    'DefineSprite_944_': 'e7', 'DefineSprite_987_': 'e8',
}

for d in sorted(os.listdir(RAW)):
    full = os.path.join(RAW, d)
    if not os.path.isdir(full):
        continue
    out = None
    for k, v in MAP.items():
        if d.startswith(k):
            out = v
            break
    if not out:
        continue
    p = os.path.join(full, '1.png')
    if not os.path.exists(p):
        print('missing', p)
        continue
    im = Image.open(p).convert('RGBA')
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    w, h = im.size
    pad = 10
    canvas = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    canvas.paste(im, (pad, pad))
    canvas.save(os.path.join(OUT, out + '.png'), optimize=True)
    print(out, canvas.size)
