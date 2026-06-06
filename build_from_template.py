import uuid, re

def nu():
    return str(uuid.uuid4())

proj_uuid = nu()

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Strategy: Keep the EXACT template structure, just replace:
# 1. UUID
# 2. title_block
# 3. lib_symbols (keep power symbols, add Device:R and Device:LED)
# 4. All component instances (replace with R1, D1, GND)
# 5. All wires (replace with our wires)
# 6. All labels (replace with Arduino_D13)

# Get GND, VCC, +5V from template lib_symbols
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

# Get Device:R and Device:LED from library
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
led_lib = get_lib_sym(dev, 'LED', 'Device:LED')

# Build new lib_symbols section
# Find the lib_symbols section in the template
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

G = 1.27

# Positions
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

# Make component instances using template format
def make_inst(lib_id, ref, value, x, y, inst_ref, pin_count):
    result = f'\t(symbol\r\n'
    result += f'\t\t(lib_id "{lib_id}")\r\n'
    result += f'\t\t(at {x} {y} 0)\r\n'
    result += f'\t\t(unit 1)\r\n'
    result += f'\t\t(exclude_from_sim no)\r\n'
    result += f'\t\t(in_bom yes)\r\n'
    result += f'\t\t(on_board yes)\r\n'
    result += f'\t\t(dnp no)\r\n'
    result += f'\t\t(uuid "{nu()}")\r\n'
    result += f'\t\t(property "Reference" "{ref}"\r\n'
    result += f'\t\t\t(at {x} {round(y + 5*G, 2)} 0)\r\n'
    result += f'\t\t\t(effects\r\n'
    result += f'\t\t\t\t(font\r\n'
    result += f'\t\t\t\t\t(size {G} {G})\r\n'
    result += f'\t\t\t\t)\r\n'
    result += f'\t\t\t)\r\n'
    result += f'\t\t)\r\n'
    result += f'\t\t(property "Value" "{value}"\r\n'
    result += f'\t\t\t(at {x} {round(y - 5*G, 2)} 0)\r\n'
    result += f'\t\t\t(effects\r\n'
    result += f'\t\t\t\t(font\r\n'
    result += f'\t\t\t\t\t(size {G} {G})\r\n'
    result += f'\t\t\t\t)\r\n'
    result += f'\t\t\t)\r\n'
    result += f'\t\t)\r\n'
    result += f'\t\t(property "Footprint" ""\r\n'
    result += f'\t\t\t(at {x} {y} 0)\r\n'
    result += f'\t\t\t(effects\r\n'
    result += f'\t\t\t\t(font\r\n'
    result += f'\t\t\t\t\t(size {G} {G})\r\n'
    result += f'\t\t\t\t)\r\n'
    result += f'\t\t\t\t(hide yes)\r\n'
    result += f'\t\t\t)\r\n'
    result += f'\t\t)\r\n'
    result += f'\t\t(property "Datasheet" "~"\r\n'
    result += f'\t\t\t(at {x} {y} 0)\r\n'
    result += f'\t\t\t(effects\r\n'
    result += f'\t\t\t\t(font\r\n'
    result += f'\t\t\t\t\t(size {G} {G})\r\n'
    result += f'\t\t\t\t)\r\n'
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

r1_inst = make_inst('Device:R', 'R1', '220', r1_x, r1_y, 'R1', 2)
d1_inst = make_inst('Device:LED', 'D1', 'LED', d1_x, d1_y, 'D1', 2)
gnd_inst = make_inst('power:GND', '#PWR1', 'GND', gnd_x, gnd_y, '#PWR1', 1)

# Wires
w_out = (
f'\t(wire (pts (xy {r1_x} {r1_p1y}) (xy {round(r1_x + 10*G, 2)} {r1_p1y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
f'\t(wire (pts (xy {r1_x} {r1_p2y}) (xy {d1_p2x} {d1_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
f'\t(wire (pts (xy {d1_p1x} {d1_y}) (xy {gnd_x} {gnd_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
)

# Label
label_out = (
f'\t(label "Arduino_D13"\r\n'
f'\t\t(at {lbl_x} {lbl_y} 0)\r\n'
f'\t\t(fields_autoplaced yes)\r\n'
f'\t\t(effects\r\n'
f'\t\t\t(font\r\n'
f'\t\t\t\t(size 1.27 1.27)\r\n'
f'\t\t\t)\r\n'
f'\t\t\t(justify left bottom)\r\n'
f'\t\t)\r\n'
f'\t\t(uuid "{nu()}")\r\n'
f'\t)\r\n'
)

# Find sections in template to replace
# Replace title block
tb_start = tpl.index('(title_block')
tb_depth = 0
i = tb_start
while i < len(tpl):
    if tpl[i] == '(': tb_depth += 1
    elif tpl[i] == ')':
        tb_depth -= 1
        if tb_depth == 0:
            tb_end = i + 1
            break
    i += 1

new_title = (
f'\t(title_block\r\n'
f'\t\t(title "LED Blink Circuit")\r\n'
f'\t\t(date "2026-06-07")\r\n'
f'\t\t(rev "1.0")\r\n'
f'\t\t(company "")\r\n'
f'\t\t(comment 1 "Arduino + Resistor + LED")\r\n'
f'\t)'
)

# Replace UUID in header
tpl = tpl.replace('"0d35483a-0b12-46cc-b9f2-896fd6831779"', f'"{proj_uuid}"')

# Replace title block (may change length, so recalculate subsequent positions)
offset = len(new_title) - (tb_end - tb_start)
tpl = tpl[:tb_start] + new_title + tpl[tb_end:]
ls_start += offset
ls_end += offset

# Replace lib_symbols
tpl = tpl[:ls_start] + new_lib_syms + tpl[ls_end:]
# Recompute ls_end as position after new lib_symbols close
ls_end = ls_start + len(new_lib_syms)

# Replace everything between lib_symbols end and sheet_instances
si_start = tpl.index('(sheet_instances')

new_content = r1_inst + d1_inst + gnd_inst + w_out + label_out
tpl = tpl[:ls_end] + '\r\n' + new_content + tpl[si_start:]

# Validate
depth = 0
for i, c in enumerate(tpl):
    if c == '(': depth += 1
    elif c == ')':
        depth -= 1
        if depth < 0:
            print(f'Extra ) at pos {i}')
            break
if depth != 0:
    print(f'Depth: {depth}')
else:
    print(f'OK: {len(tpl)} bytes')

with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'wb') as f:
    f.write(tpl.encode('utf-8'))

# Generate/update project file with the correct UUID
import json
proj_path = 'C:/Users/DELL/my-board/my-board.kicad_pro'
with open(proj_path, 'r') as f:
    proj = json.load(f)
proj['sheets'] = [[proj_uuid, "Root"]]
with open(proj_path, 'w') as f:
    json.dump(proj, f, indent=2)
print('Written (sch + proj)')
