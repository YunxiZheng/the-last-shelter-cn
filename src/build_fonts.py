# -*- coding: utf-8 -*-
import io, json, os
from fontTools import subset
from fontTools.ttLib import TTFont

BASE = 'D:/deepseek harness workplace/last-shelter-mod'
T = json.load(io.open(os.path.join(BASE, 'data', 'translation.json'), encoding='utf-8'))
texts = list(T.values())
chars = set(''.join(texts))
# ensure ascii glyphs
chars |= set(chr(c) for c in range(0x20, 0x7f))
# ensure special chars
chars |= set('×—…“”‘’©Ⅱ')
unicodes = sorted(ord(c) for c in chars)

def make(src, out, font_number=0):
    args = [
        src,
        '--font-number=%d' % font_number,
        '--unicodes=' + ','.join('U+%04X' % u for u in unicodes),
        '--output-file=' + out,
        '--layout-features=*',
        '--no-hinting',
        '--desubroutinize',
        '--name-IDs=*',
        '--drop-tables+=DSIG',
    ]
    subset.main(args)
    f = TTFont(out)
    print(out, os.path.getsize(out), 'glyphs', len(f.getBestCmap()))

make('C:/Windows/Fonts/msyhbd.ttc', os.path.join(BASE, 'fonts', 'cjk-bold.ttf'))
make('C:/Windows/Fonts/msyh.ttc', os.path.join(BASE, 'fonts', 'cjk-regular.ttf'))

# report font-0 texts
data = json.load(io.open(os.path.join(BASE, 'data', 'texts.json'), encoding='utf-8'))
for x in data:
    if x['font'] == 0:
        print('font0', x['id'], repr(x['text']))
