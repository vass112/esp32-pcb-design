with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

import re
# Find first label
idx = tpl.index('(label "D13"')
print("D13 Label section:")
depth = 0
i = idx
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            print(repr(tpl[idx:i+1]))
            break
    i += 1

print()

# Find a wire near D13
print("Wire near that label:")
wire_start = tpl.find('(wire', idx - 200)
if wire_start >= 0 and wire_start < idx:
    depth = 0
    i = wire_start
    while i < len(tpl):
        if tpl[i] == '(': depth += 1
        elif tpl[i] == ')':
            depth -= 1
            if depth == 0:
                print(repr(tpl[wire_start:i+1]))
                break
        i += 1
