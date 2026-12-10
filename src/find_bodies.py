import io, os, re

base = 'D:/deepseek harness workplace/last-shelter-mod/as_ids/scripts'
targets = {
    'Colony/LevelPreviewWindow.as': ['"Mission "'],
    'ColonyCommon/GUI/WinWindow.as': ['" guns)"', '"Awarded if lost less than "'],
    'ColonyCommon/WaveRenderer.as': ['"Go!"', '"n/a"'],
    'Colony/SelectLevelWindow.as': ['" XP"'],
    'Colony/SelectSlotWindow.as': ['"LV "'],
    'ColonyCommon/GUI/WaveInformer.as': ['"x "'],
    'ColonyCommon/GotMoneyGraphic.as': ['"+ "'],
}
for rel, lits in targets.items():
    p = os.path.join(base, rel)
    if not os.path.exists(p):
        print('missing', rel); continue
    lines = io.open(p, encoding='utf-8', errors='replace').read().splitlines()
    for lit in lits:
        for i, l in enumerate(lines):
            if lit in l:
                # walk back to method body index
                j = i
                body = None
                while j >= 0:
                    m = re.search(r'method body index:\s*(\d+)', lines[j])
                    if m:
                        body = m.group(1); break
                    j -= 1
                print(f'{rel} | {lit} | line {i+1} | body {body}')
