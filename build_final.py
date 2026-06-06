import re, uuid

G = 1.27

def rnd(x):
    return round(x, 2)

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

gnd_sym = extract_sym(tpl, 'power:GND')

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

r_sym = get_lib_sym(dev, 'R', 'Device:R')
led_sym = get_lib_sym(dev, 'LED', 'Device:LED')

OFF = 3.81
OFF_4 = 5.08

r1_x = rnd(56 * G)
r1_y = rnd(88 * G)
r1_p1y = rnd(r1_y + OFF)
r1_p2y = rnd(r1_y - OFF)

lbl_x = r1_x
lbl_y = r1_p1y

d1_x = rnd(90 * G)
d1_y = r1_p2y
d1_p2x = rnd(d1_x + OFF)
d1_p1x = rnd(d1_x - OFF)

gnd_x = d1_p1x
gnd_y = rnd(104 * G)

def make_symbol(lib_id, ref, value, x, y, inst_ref, pin_count, p1y=None, p2y=None,
                footprint='~', datasheet='~', desc=''):
    result = f'\t(symbol\r\n'
    result += f'\t\t(lib_id "{lib_id}")\r\n'
    result += f'\t\t(at {x} {y} 0)\r\n'
    result += f'\t\t(unit 1)\r\n'
    result += f'\t\t(exclude_from_sim no)\r\n'
    result += f'\t\t(in_bom yes)\r\n'
    result += f'\t\t(on_board yes)\r\n'
    result += f'\t\t(dnp no)\r\n'
    result += f'\t\t(uuid "{nu()}")\r\n'

    px_ref = x
    py_ref = p1y if p1y is not None else rnd(y - OFF_4)
    px_val = x
    py_val = p2y if p2y is not None else rnd(y + OFF_4)

    prop_defs = [
        ("Reference", ref, px_ref, py_ref),
        ("Value", value, px_val, py_val),
        ("Footprint", footprint, x, y),
        ("Datasheet", datasheet, x, y),
    ]
    if desc:
        prop_defs.append(("Description", desc, x, y))

    for pname, pval, px, py in prop_defs:
        hide = pname in ("Footprint", "Datasheet", "Description")
        result += f'\t\t(property "{pname}" "{pval}"\r\n'
        result += f'\t\t\t(at {px} {py} 0)\r\n'
        result += f'\t\t\t(effects\r\n'
        result += f'\t\t\t\t(font\r\n'
        result += f'\t\t\t\t\t(size {G} {G})\r\n'
        result += f'\t\t\t\t)\r\n'
        if hide:
            result += f'\t\t\t\t(hide yes)\r\n'
        result += f'\t\t\t)\r\n'
        result += f'\t\t)\r\n'

    for p in range(1, pin_count + 1):
        result += f'\t\t(pin "{p}"\r\n'
        result += f'\t\t\t(uuid "{nu()}")\r\n'
        result += f'\t\t)\r\n'

    result += f'\t\t(instances\r\n'
    result += f'\t\t\t(project "my-board"\r\n'
    result += f'\t\t\t\t(path "/{proj_uuid}"\r\n'
    result += f'\t\t\t\t\t(reference "{inst_ref}")\r\n'
    result += f'\t\t\t\t\t(unit 1)\r\n'
    result += f'\t\t\t\t)\r\n'
    result += f'\t\t\t)\r\n'
    result += f'\t\t)\r\n'
    result += f'\t)\r\n'
    return result

r1_inst = make_symbol('Device:R', 'R1', '220', r1_x, r1_y, 'R1', 2, p1y=r1_p1y, p2y=r1_p2y)
d1_inst = make_symbol('Device:LED', 'D1', 'LED', d1_x, d1_y, 'D1', 2, p1y=d1_y, p2y=d1_y)
gnd_inst = make_symbol('power:GND', '#PWR1', 'GND', gnd_x, gnd_y, '#PWR1', 1, p1y=gnd_y, p2y=gnd_y)

# Wires
# Label directly at R1 pin1, no separate wire segment needed
wire1 = ''
wire2 = f'\t(wire (pts (xy {r1_x} {r1_p2y}) (xy {d1_p2x} {d1_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
wire3 = f'\t(wire (pts (xy {d1_p1x} {d1_y}) (xy {gnd_x} {gnd_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'

wires = wire1 + wire2 + wire3

# Label
label = (
f'\t(label "Arduino_D13"\r\n'
f'\t\t(at {lbl_x} {lbl_y} 0)\r\n'
f'\t\t(fields_autoplaced yes)\r\n'
f'\t\t(effects\r\n'
f'\t\t\t(font\r\n'
f'\t\t\t\t(size {G} {G})\r\n'
f'\t\t\t)\r\n'
f'\t\t\t(justify left bottom)\r\n'
f'\t\t)\r\n'
f'\t\t(uuid "{nu()}")\r\n'
f'\t)\r\n'
)

# Header
header = (
f'(kicad_sch\r\n'
f'\t(version 20231120)\r\n'
f'\t(generator "eeschema")\r\n'
f'\t(generator_version "8.0")\r\n'
f'\t(uuid "{proj_uuid}")\r\n'
f'\t(paper "A4")\r\n'
f'\t(title_block\r\n'
f'\t\t(title "LED Blink Circuit")\r\n'
f'\t\t(date "2026-06-07")\r\n'
f'\t\t(rev "1.0")\r\n'
f'\t\t(company "")\r\n'
f'\t\t(comment 1 "Arduino + Resistor + LED")\r\n'
f'\t)\r\n'
)

lib_syms = '(lib_symbols\r\n'
lib_syms += gnd_sym + '\r\n'
lib_syms += r_sym + '\r\n'
lib_syms += led_sym + '\r\n'
lib_syms += ')\r\n'

sheet_inst = (
f'\t(sheet_instances\r\n'
f'\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t(page "1")\r\n'
f'\t\t)\r\n'
f'\t)\r\n'
)

sym_inst = (
f'\t(symbol_instances\r\n'
f'\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t(reference "R1")\r\n'
f'\t\t\t(unit 1)\r\n'
f'\t\t)\r\n'
f'\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t(reference "D1")\r\n'
f'\t\t\t(unit 1)\r\n'
f'\t\t)\r\n'
f'\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t(reference "#PWR1")\r\n'
f'\t\t\t(unit 1)\r\n'
f'\t\t)\r\n'
f'\t)\r\n'
)

# Template order: header, lib_symbols, component instances, wires, labels, sheet_instances, symbol_instances
content = (header + lib_syms + r1_inst + d1_inst + gnd_inst + wires + label + sheet_inst + sym_inst + ')\r\n')

depth = 0
for i, c in enumerate(content):
    if c == '(': depth += 1
    elif c == ')':
        depth -= 1
        if depth < 0:
            print(f'Extra ) at pos {i}')
            break
if depth != 0:
    print(f'Depth: {depth}')
else:
    print(f'OK: {len(content)} bytes')

with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'wb') as f:
    f.write(content.encode('utf-8'))
print('Written')
