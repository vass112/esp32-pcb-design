import re

with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    data = f.read().decode('utf-8')

# Find exact "(symbol "R""
idx = data.index('(symbol "R"')
print(f'Found at pos {idx}')

# Extract the R symbol
depth = 0
i = idx
while i < len(data):
    if data[i] == '(': depth += 1
    elif data[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = data[idx:i+1]
            break
    i += 1

print(f'R symbol length: {len(r_sym)}')

# Find all pin definitions
pos = 0
pin_num = 0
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
                if 'passive' in sec or 'input' in sec or 'output' in sec or 'bidirectional' in sec or 'tri_state' in sec or 'power_in' in sec or 'power_out' in sec or 'open_collector' in sec or 'open_emitter' in sec or 'not_connected' in sec or 'unconnected' in sec:
                    num_m = re.search(r'\(number "(\d+)"', sec)
                    at_m = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', sec)
                    if num_m and at_m:
                        print(f'  Pin {num_m.group(1)}: at ({at_m.group(1)}, {at_m.group(2)})')
                        pin_num += 1
                pos = j + 1
                break
        j += 1
    if pin_num >= 10:
        break
