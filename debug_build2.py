import uuid, re

def nu():
    return str(uuid.uuid4())

proj_uuid = nu()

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
vcc_lib = extract_sym(tpl, 'power:VCC')
p5v_lib = extract_sym(tpl, 'power:+5V')
p33_lib = extract_sym(tpl, 'power:+3.3V')

# Check depth of each lib symbol
for name, sym in [('GND', gnd_lib), ('VCC', vcc_lib), ('+5V', p5v_lib), ('+3.3V', p33_lib)]:
    depth = 0
    for c in sym:
        if c == '(': depth += 1
        elif c == ')':
            depth -= 1
    print(f'{name}: depth={depth}, len={len(sym)}')

new_lib = f'(lib_symbols\r\n{gnd_lib}\r\n{vcc_lib}\r\n{p5v_lib}\r\n{p33_lib}\r\n)\r\n'
depth = 0
for c in new_lib:
    if c == '(': depth += 1
    elif c == ')':
        depth -= 1
print(f'new_lib depth: {depth}')

# Check what template has
ls_start = tpl.index('(lib_symbols')
depth = 0
i = ls_start
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            tpl_lib = tpl[ls_start:i+1]
            print(f'template lib_symbols depth check: depth after = {depth}')
            break
    i += 1

# Check text around the boundary
print(f'After new_lib closing: {repr(new_lib[-20:])}')
print(f'After tpl lib closing: {repr(tpl_lib[-20:])}')
