with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

import re
# Find any label
for m in re.finditer(r'\(label "[^"]*"', tpl):
    print(m.group())
    idx = m.start()
    depth = 0
    i = idx
    while i < len(tpl):
        if tpl[i] == '(': depth += 1
        elif tpl[i] == ')':
            depth -= 1
            if depth == 0:
                print(repr(tpl[idx:i+1]))
                print()
                break
        i += 1
    if tpl[idx:idx+100].count('(') > 5:
        break
