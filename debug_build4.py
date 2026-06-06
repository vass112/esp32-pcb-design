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

# Check each symbol's depth
for name, sym in [('GND', gnd_lib), ('VCC', vcc_lib), ('+5V', p5v_lib), ('+3.3V', p33_lib)]:
    d = 0
    for c in sym:
        if c == '(': d += 1
        elif c == ')': d -= 1
    print(f'{name}: depth {d}, starts with {repr(sym[:30])}, ends with {repr(sym[-30:])}')

# Now test the full template lib_symbols replacement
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

# Extract the ORIGINAL lib_symbols text and check it
orig_lib = tpl[ls_start:ls_end]
print(f'Original lib_symbols: {ls_start} to {ls_end}, len={len(orig_lib)}')

# Build new lib_symbols like the script does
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
                sym = sym.replace('\n', '\r\n')
                return sym
        i += 1
    return None

r_lib = get_lib_sym(dev, 'R', 'Device:R')
led_lib = get_lib_sym(dev, 'LED', 'Device:LED')

for name, sym in [('R_lib', r_lib), ('LED_lib', led_lib)]:
    d = 0
    for c in sym:
        if c == '(': d += 1
        elif c == ')': d -= 1
    print(f'{name}: depth {d}, starts with {repr(sym[:40])}')

new_lib = (
'(lib_symbols\r\n'
f'{gnd_lib}\r\n'
f'{vcc_lib}\r\n'
f'{p5v_lib}\r\n'
f'{p33_lib}\r\n'
f'{r_lib}\r\n'
f'{led_lib}\r\n'
')\r\n'
)

d = 0
for c in new_lib:
    if c == '(': d += 1
    elif c == ')': d -= 1
print(f'new_lib: depth {d}')

# Now actually do the replacement
tpl2 = tpl[:93] + f'"{nu()}"' + tpl[108:]
tpl2 = tpl2[:ls_start] + new_lib + tpl2[ls_end:]

d = 0
for i, c in enumerate(tpl2):
    if c == '(': d += 1
    elif c == ')': d -= 1
    if d < 0:
        print(f'Extra ) at absolute pos {i}')
        break
print(f'After replacement depth: {d}')

# Check the boundary
print(f'tpl2 around new lib end: {repr(tpl2[ls_start + len(new_lib) - 20 : ls_start + len(new_lib) + 80])}')
