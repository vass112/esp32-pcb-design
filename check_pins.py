with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

import re
def show_pins(text, name):
    idx = text.index(f'(symbol "{name}"')
    depth = 0
    i = idx
    while i < len(text):
        if text[i] == '(': depth += 1
        elif text[i] == ')':
            depth -= 1
            if depth == 0:
                sym = text[idx:i+1]
                for m in re.finditer(r'\(pin\s+"(\d+)"\s+\(at\s+([-\d.]+)\s+([-\d.]+)\s+(\d+)\)', sym):
                    print(f'  Pin {m.group(1)}: at ({m.group(2)}, {m.group(3)}) rot {m.group(4)}')
                return
        i += 1

print('Device:R:')
show_pins(dev, 'R')
print()
print('Device:LED:')
show_pins(dev, 'LED')
