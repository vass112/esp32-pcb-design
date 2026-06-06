import re

with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

idx = dev.index('(symbol "R"')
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

print(f'R symbol length: {len(r_sym)}')
print(f'First 300 chars:')
print(r_sym[:300])
print()
print('--- Pin sections ---')

# Find pin sections manually
pos = 0
while True:
    pi = r_sym.find('(pin passive line', pos)
    if pi < 0:
        break
    depth = 0
    j = pi
    while j < len(r_sym):
        if r_sym[j] == '(': depth += 1
        elif r_sym[j] == ')':
            depth -= 1
            if depth == 0:
                pin_section = r_sym[pi:j+1]
                num_m = re.search(r'\(number "(\d+)"', pin_section)
                at_m = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', pin_section)
                print(f'  From pos {pi}:')
                if num_m:
                    print(f'    Number: {num_m.group(1)}')
                if at_m:
                    print(f'    At: ({at_m.group(1)}, {at_m.group(2)}) rot {at_m.group(3)}')
                print(f'    Full: {repr(pin_section)}')
                print()
                pos = j + 1
                break
        j += 1
