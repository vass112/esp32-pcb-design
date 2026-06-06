import re

with open('C:/Users/DELL/my-board/my-board.kicad_sch') as f:
    c = f.read()

# Check if Device:R has unit_id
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

# Check for unit_id
for m in re.finditer(r'unit_id', r_sym):
    print(f'Found unit_id at pos {m.start()}')
    
# Also check for just "unit" in the symbol definition
if 'unit' in r_sym:
    for m in re.finditer(r'\(unit[^)]*\)', r_sym):
        print(f'Unit info: {m.group()}')
        
print(f'R sym first 200 chars: {r_sym[:200]}')

# Check if there are any pin alternates
pin_count = 0
pos = 0
while True:
    pi = r_sym.find('(pin ', pos)
    if pi < 0: break
    depth = 0
    j = pi
    while j < len(r_sym):
        if r_sym[j] == '(': depth += 1
        elif r_sym[j] == ')':
            depth -= 1
            if depth == 0:
                sec = r_sym[pi:j+1]
                num_m = re.search(r'\(number "(\d+)"', sec)
                bit_m = re.search(r'\(alternate (\d+)\)', sec)
                if num_m:
                    alt = f' (alternate: {bit_m.group(1)})' if bit_m else ''
                    print(f'  Pin {num_m.group(1)}{alt}')
                    pin_count += 1
                pos = j + 1
                break
        j += 1
print(f'Total pins in lib: {pin_count}')
