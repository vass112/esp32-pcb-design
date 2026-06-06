import uuid, re

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Get Device:R from library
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

# Add R to lib_symbols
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

# Insert R before closing )
new_lib = tpl[ls_start:ls_end-1] + '\r\n' + r_lib + '\r\n' + tpl[ls_end-1:ls_end]
tpl = tpl[:ls_start] + new_lib + tpl[ls_end:]

# Recalculate ls_end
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

# Add R1 instance at (76.2, 60.96) - somewhere on the schematic
# R1 pin1 at (76.2, 60.96+3.81=64.77)
# R1 pin2 at (76.2, 60.96-3.81=57.15)

proj_uuid = '0d35483a-0b12-46cc-b9f2-896fd6831779'
G = 1.27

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
    lines.append(f'\t\t(uuid "{str(uuid.uuid4())}")')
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
        lines.append(f'\t\t\t(uuid "{str(uuid.uuid4())}")')
        lines.append(f'\t\t)')
    lines.append(f'\t\t(instances')
    lines.append(f'\t\t\t(project "Arduino_Nano"')
    lines.append(f'\t\t\t\t(path "/{proj_uuid}"')
    lines.append(f'\t\t\t\t\t(reference "{inst_ref}")')
    lines.append(f'\t\t\t\t\t(unit 1)')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t)')
    return '\r\n'.join(lines) + '\r\n'

r1_x = round(80 * G, 2)
r1_y = round(46 * G, 2)
r1_inst = make_inst('Device:R', 'R1', '220', r1_x, r1_y, 'R1', 2)

# Add label at R1 pin1
label_out = (
f'\t(label "TEST_R1_LABEL"\r\n'
f'\t\t(at {r1_x} {round(r1_y + 3*G, 2)} 0)\r\n'
f'\t\t(fields_autoplaced yes)\r\n'
f'\t\t(effects\r\n'
f'\t\t\t(font\r\n'
f'\t\t\t\t(size 1.27 1.27)\r\n'
f'\t\t\t)\r\n'
f'\t\t\t(justify left bottom)\r\n'
f'\t\t)\r\n'
f'\t\t(uuid "{str(uuid.uuid4())}")\r\n'
f'\t)\r\n'
)

# Insert R1 instance and label before sheet_instances
si_start = tpl.index('(sheet_instances')
tpl = tpl[:si_start] + r1_inst + label_out + tpl[si_start:]

depth = 0
for c in tpl:
    if c == '(': depth += 1
    elif c == ')': depth -= 1
    if depth < 0:
        print('Extra )')
        break
print(f'Depth: {depth}, len: {len(tpl)}')

with open('C:/Users/DELL/my-board/test_add_r.kicad_sch', 'wb') as f:
    f.write(tpl.encode('utf-8'))
print('Written')
