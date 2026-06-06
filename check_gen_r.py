with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    c = f.read().decode('utf-8')

import re

# Find Device:R lib symbol
idx = c.index('(symbol "Device:R"')
depth = 0
i = idx
while i < len(c):
    if c[i] == '(': depth += 1
    elif c[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = c[idx:i+1]
            break
    i += 1

print("=== Device:R lib symbol pins ===")
# Find all pin definitions
for m in re.finditer(r'\(pin passive line.*?\(at ([\d.-]+) ([\d.-]+) (\d+)\).*?\(number "(\d+)"[\s\S]*?\)\s*\)', r_sym):
    print(f'  Pin {m.group(4)}: at ({m.group(1)}, {m.group(2)}) rot {m.group(3)}')
