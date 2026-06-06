with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

import re
# Find all symbol definitions containing "R"
for m in re.finditer(r'\(symbol "([^"]*)"', dev):
    name = m.group(1)
    if 'R' in name or 'r' in name:
        print(f'Found: {name}')
