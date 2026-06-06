import uuid, re, subprocess

def nu():
    return str(uuid.uuid4())

proj_uuid = nu()

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

G = 1.27
r1_x = round(56 * G, 2)
r1_y = round(88 * G, 2)
r1_p1y = round(r1_y + 3*G, 2)
r1_p2y = round(r1_y - 3*G, 2)

# Use template's GND lib symbol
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

# NO lib_symbols section at all - let KiCad load from library
# Just include GND in lib_symbols (which is already in the template)
# For R, DON'T include it in lib_symbols - let KiCad resolve it from the library

# Take the template and just replace the section between lib_symbols end and sheet_instances
# Keep ALL original lib_symbols (don't add R)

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

# Keep original lib_symbols
# Replace everything after lib_symbols

si_start = tpl.index('(sheet_instances')

def make_inst(lib_id, ref, value, x, y, inst_ref, pin_count):
    result = f'\t(symbol\r\n\t\t(lib_id "{lib_id}")\r\n\t\t(at {x} {y} 0)\r\n\t\t(unit 1)\r\n\t\t(exclude_from_sim no)\r\n\t\t(in_bom yes)\r\n\t\t(on_board yes)\r\n\t\t(dnp no)\r\n\t\t(uuid "{nu()}")\r\n'
    result += f'\t\t(property "Reference" "{ref}"\r\n\t\t\t(at {x} {round(y + 5*G, 2)} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t)\r\n\t\t)\r\n'
    result += f'\t\t(property "Value" "{value}"\r\n\t\t\t(at {x} {round(y - 5*G, 2)} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t)\r\n\t\t)\r\n'
    result += f'\t\t(property "Footprint" ""\r\n\t\t\t(at {x} {y} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t\t(hide yes)\r\n\t\t\t)\r\n\t\t)\r\n'
    result += f'\t\t(property "Datasheet" "~"\r\n\t\t\t(at {x} {y} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t\t(hide yes)\r\n\t\t\t)\r\n\t\t)\r\n'
    for p in range(1, pin_count + 1):
        result += f'\t\t(pin "{p}"\r\n\t\t\t(uuid "{nu()}")\r\n\t\t)\r\n'
    result += f'\t\t(instances\r\n\t\t\t(project "my-board"\r\n\t\t\t\t(path "/{proj_uuid}"\r\n\t\t\t\t\t(reference "{inst_ref}")\r\n\t\t\t\t\t(unit 1)\r\n\t\t\t\t)\r\n\t\t\t)\r\n\t\t)\r\n\t)\r\n'
    return result

r1_inst = make_inst('Device:R', 'R1', '220', r1_x, r1_y, 'R1', 2)
gnd_inst = make_inst('power:GND', '#PWR1', 'GND', r1_x, round(104*G,2), '#PWR1', 1)

# Wire from R1 pin1 (top) going right, no label
# Wire from R1 pin2 (bottom) going to GND
wires = (
f'\t(wire (pts (xy {r1_x} {r1_p1y}) (xy {round(r1_x + 10*G, 2)} {r1_p1y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
f'\t(wire (pts (xy {r1_x} {r1_p2y}) (xy {r1_x} {round(104*G, 2)})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
)

tpl = tpl.replace('"0d35483a-0b12-46cc-b9f2-896fd6831779"', f'"{proj_uuid}"')
new_content = r1_inst + gnd_inst + wires
tpl = tpl[:ls_end] + '\r\n' + new_content + tpl[si_start:]

# Quick validation
depth = 0
for c in tpl:
    if c == '(': depth += 1
    elif c == ')': depth -= 1
if depth == 0:
    print(f'OK: {len(tpl)} bytes')
else:
    print(f'BAD depth: {depth}')

with open('C:/Users/DELL/my-board/test_original.kicad_sch', 'wb') as f:
    f.write(tpl.encode('utf-8'))

# Run ERC
result = subprocess.run([r'C:\Program Files\KiCad\8.0\bin\kicad-cli.exe', 'sch', 'erc', '-o', r'C:\Users\DELL\my-board\test_original.rpt', r'C:\Users\DELL\my-board\test_original.kicad_sch'], capture_output=True, text=True)
print(result.stdout)

# Export netlist
result = subprocess.run([r'C:\Program Files\KiCad\8.0\bin\kicad-cli.exe', 'sch', 'export', 'netlist', '-o', r'C:\Users\DELL\my-board\test_original.net', r'C:\Users\DELL\my-board\test_original.kicad_sch'], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
