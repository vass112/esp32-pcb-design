with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

idx = dev.index('(symbol "R"')
print('R starts at:', idx)
print('Chars before:', repr(dev[idx-10:idx]))

depth = 0
i = idx
while i < len(dev):
    if dev[i] == '(': depth += 1
    elif dev[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = dev[idx:i+1]
            break
    i += 1
print('R sym length:', len(r_sym))
print('First 100:', repr(r_sym[:100]))

import re
# Find pin sections more carefully
pin_sections = re.findall(r'\(pin passive line.*?\(number "(\d+)".*?\(at ([\d.-]+) ([\d.-]+) (\d+)\).*?\)\s*\)', r_sym, re.DOTALL)
for pin_num, x, y, rot in pin_sections:
    print(f'  Pin {pin_num}: at ({x}, {y}) rot {rot}')
