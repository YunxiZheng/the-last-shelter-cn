import re, sys, io

src = 'D:/deepseek harness workplace/last-shelter-mod/pcode_id/scripts/ColonyCommon/WeaponBehaviour.pcode'
lines = io.open(src, encoding='utf-8').read().splitlines()

# locate trait block for IsTargetVisible
start = None
for i, l in enumerate(lines):
    if 'trait method' in l and '"IsTargetVisible"' in l:
        start = i
        break
assert start is not None, 'not found'
end = None
for j in range(start + 1, len(lines)):
    if 'end ; method' in lines[j]:
        end = j
        break
assert end is not None
block = lines[start:end + 1]
print('block lines', start + 1, end + 1, 'count', len(block))

# find callproperty Dot ... pushbyte 0 ... ifnlt
idx = None
for k in range(len(block)):
    if 'callproperty QName(PackageNamespace(""),"Dot"), 2' in block[k]:
        # next lines: getlocal 4, iftrue ofs009d, pushbyte 0, ifnlt ofs009f
        for m in range(k + 1, min(k + 8, len(block))):
            if block[m].strip() == 'pushbyte 0':
                idx = m
                break
        break
assert idx is not None, 'dot pushbyte not found'
print('patching line', idx + 1, ':', block[idx].strip())
block[idx] = block[idx].replace('pushbyte 0', 'pushbyte -1')

out = 'D:/deepseek harness workplace/last-shelter-mod/patch/IsTargetVisible.pcode'
import os
os.makedirs(os.path.dirname(out), exist_ok=True)
io.open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(block) + '\n')
print('written', out)
