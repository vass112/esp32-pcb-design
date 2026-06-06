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

new_lib_syms = (
'(lib_symbols\r\n'
f'{gnd_lib}\r\n'
f'{vcc_lib}\r\n'
f'{p5v_lib}\r\n'
f'{p33_lib}\r\n'
f'{r_lib}\r\n'
f'{led_lib}\r\n'
')\r\n'
)

# Check depth of new_lib_syms
d = 0
for c in new_lib_syms:
    if c == '(': d += 1
    elif c == ')': d -= 1
print(f'new_lib_syms depth: {d}')

# Find sections in template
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
print(f'ls_end at {ls_end}, char={repr(tpl[ls_end])}')

# Create modified template
tpl2 = tpl[:93] + f'"{nu()}"' + tpl[108:]  # Replace UUID
tpl2 = tpl2[:ls_start] + new_lib_syms + tpl2[ls_end:]

# Now find the section between lib_symbols and sheet_instances
si_start = tpl2.index('(sheet_instances')
print(f'si_start at {si_start}')

# Find ls_end in tpl2
ls2_start = tpl2.index('(lib_symbols')
depth = 0
i = ls2_start
while i < len(tpl2):
    if tpl2[i] == '(': depth += 1
    elif tpl2[i] == ')':
        depth -= 1
        if depth == 0:
            ls2_end = i + 1
            break
    i += 1
print(f'ls2_end at {ls2_end}')

# Check depth of everything
d = 0
for c in tpl2:
    if c == '(': d += 1
    elif c == ')': d -= 1
    if d < 0:
        print(f'Extra ) at position {tpl2.index(c, max(0, tpl2.index(c)-10))}')
        #  but correct position is tricky
        break
print(f'After template mods, depth={d}')

# Now simulate the full replacement
G = 1.27
r1_x = round(56 * G, 2)
r1_y = round(88 * G, 2)
r1_p1y = round(r1_y + 3*G, 2)
r1_p2y = round(r1_y - 3*G, 2)
d1_x = round(90 * G, 2)
d1_y = r1_p2y
d1_p2x = round(d1_x + 3*G, 2)
d1_p1x = round(d1_x - 3*G, 2)
gnd_x = d1_p1x
gnd_y = round(104 * G, 2)
lbl_x = r1_x
lbl_y = r1_p1y

def make_inst(lib_id, ref, value, x, y, inst_ref, pin_count):
    lines = []
    lines.append(f'\t(symbol')
    lines.append(f'\t\t(lib_id "{lib_id}")')
    lines.append(f'\t\t(at {x} {y} 0)')
    lines.append(f'\t\t(unit 1)')
    lines.append(f'\t\t(exclude_from_sim no)')
    lines.append(f'\t\t(in_bom yes)')
    lines.append(f'\t\t(on_board yes)')
    lines.append(f'\t\t(dnp no)')
    lines.append(f'\t\t(uuid "{nu()}")')
    lines.append(f'\t\t(property "Reference" "{ref}"')
    lines.append(f'\t\t\t(at {x} {round(y + 3*G, 2)} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t\t(property "Value" "{value}"')
    lines.append(f'\t\t\t(at {x} {round(y - 3*G, 2)} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t\t(property "Footprint" ""')
    lines.append(f'\t\t\t(at {x} {y} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t\t(hide yes)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t\t(property "Datasheet" "~"')
    lines.append(f'\t\t\t(at {x} {y} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t\t(hide yes)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    for p in range(1, pin_count + 1):
        lines.append(f'\t\t(pin "{p}"')
        lines.append(f'\t\t\t(uuid "{nu()}")')
        lines.append(f'\t\t)')
    lines.append(f'\t\t(instances')
    lines.append(f'\t\t\t(project "my-board"')
    lines.append(f'\t\t\t\t(path "/{proj_uuid}"')
    lines.append(f'\t\t\t\t\t(reference "{inst_ref}")')
    lines.append(f'\t\t\t\t\t(unit 1)')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t)')
    return '\r\n'.join(lines) + '\r\n'

r1 = make_inst('Device:R', 'R1', '220', r1_x, r1_y, 'R1', 2)
d1 = make_inst('Device:LED', 'D1', 'LED', d1_x, d1_y, 'D1', 2)
g1 = make_inst('power:GND', '#PWR1', 'GND', gnd_x, gnd_y, '#PWR1', 1)

w = f'\t(wire (pts (xy {r1_x} {r1_p2y}) (xy {d1_p2x} {d1_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
w += f'\t(wire (pts (xy {d1_p1x} {d1_y}) (xy {gnd_x} {gnd_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'

l = f'\t(label "Arduino_D13"\r\n'
l += f'\t\t(at {lbl_x} {lbl_y} 0)\r\n'
l += f'\t\t(fields_autoplaced yes)\r\n'
l += f'\t\t(effects\r\n'
l += f'\t\t\t(font\r\n'
l += f'\t\t\t\t(size 1.27 1.27)\r\n'
l += f'\t\t\t)\r\n'
l += f'\t\t\t(justify left bottom)\r\n'
l += f'\t\t)\r\n'
l += f'\t\t(uuid "{nu()}")\r\n'
l += f'\t)\r\n'

new_content = r1 + d1 + g1 + w + l
for name, val in [('r1', r1), ('d1', d1), ('g1', g1), ('w', w), ('l', l), ('new_content', new_content)]:
    d = 0
    for c in val:
        if c == '(': d += 1
        elif c == ')': d -= 1
    print(f'{name}: depth={d}')

# Do the final replacement
result = tpl2[:ls2_end] + '\r\n' + new_content + tpl2[si_start:]

d = 0
for i, c in enumerate(result):
    if c == '(': d += 1
    elif c == ')':
        d -= 1
        if d < 0:
            print(f'Extra ) at pos {i}')
            print(f'Context: {repr(result[i-50:i+50])}')
            break
if d == 0:
    print('Final depth: OK')
else:
    print(f'Final depth: {d}')
