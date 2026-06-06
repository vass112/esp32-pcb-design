import uuid, re

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

def extract_sym(text, name):
    idx = text.index(f'(symbol "{name}"')
    depth = 0
    i = idx
    while i < len(text):
        if text[i] == '(': depth += 1
        elif text[i] == ')':
            depth -= 1
            if depth == 0:
                return text[idx:i+1]
        i += 1
    return None

gnd_lib = extract_sym(tpl, 'power:GND')

with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

def get_lib_sym(text, name, new_name):
    idx = text.index(f'(symbol "{name}"')
    depth = 0
    i = idx
    while i < len(text):
        if text[i] == '(': depth += 1
        elif text[i] == ')':
            depth -= 1
            if depth == 0:
                sym = text[idx:i+1]
                sym = re.sub(r'^\(symbol\s+"[^"]*"', f'(symbol "{new_name}"', sym)
                return sym
        i += 1
    return None

r_lib = get_lib_sym(dev, 'R', 'Device:R')

# Check line endings
print('gnd_lib first 50:', repr(gnd_lib[:50]))
print('gnd_lib last 30:', repr(gnd_lib[-30:]))
print('r_lib first 50:', repr(r_lib[:50]))
print('r_lib last 30:', repr(r_lib[-30:]))

# Check for \r\r in r_lib
if '\r\r' in r_lib:
    print('WARNING: r_lib has \\r\\r')
    idx = r_lib.index('\r\r')
    print(f'Context: {repr(r_lib[max(0,idx-20):idx+30])}')

# Build new lib_symbols and check depth
new_lib = f'(lib_symbols\r\n{gnd_lib}\r\n{r_lib}\r\n)\r\n'
d = 0
for c in new_lib:
    if c == '(': d += 1
    elif c == ')': d -= 1
print(f'new_lib depth: {d}')

# Check the template's original lib_symbols
ls_start = tpl.index('(lib_symbols')
depth = 0
i = ls_start
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            ls_end = i + 1
            break
    i += 1

print(f'Original lib_symbols: length {ls_end - ls_start}')
# Show area right after lib_symbols closing
print(f'After orig lib closing: {repr(tpl[ls_end:ls_end+50])}')
