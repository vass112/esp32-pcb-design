import re, uuid

# Read the template in binary to preserve exact line endings
with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    raw = f.read()

text = raw.decode('utf-8')

# Find lib_symbols boundaries
lib_start = text.index('(lib_symbols')
depth = 0
i = lib_start
while i < len(text):
    if text[i] == '(': depth += 1
    elif text[i] == ')':
        depth -= 1
        if depth == 0:
            lib_end = i + 1
            break
    i += 1

# Extract only the GND symbol from template's lib_symbols
gnd_idx = text.find('(symbol "power:GND"', lib_start, lib_end)
i = gnd_idx
depth = 0
while i < len(text):
    if text[i] == '(': depth += 1
    elif text[i] == ')':
        depth -= 1
        if depth == 0:
            gnd_sym = text[gnd_idx:i+1]
            break
    i += 1

print(f'GND sym: {len(gnd_sym)} bytes')
print(f'GND newlines: {repr(gnd_sym[-20:])}')

# Also get Device symbols from library (with proper line endings)
with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev_raw = f.read()
dev_text = dev_raw.decode('utf-8')

def get_sym(content, name, new_name):
    idx = content.find(f'(symbol "{name}"')
    i = idx
    depth = 0
    while i < len(content):
        if content[i] == '(': depth += 1
        elif content[i] == ')':
            depth -= 1
            if depth == 0:
                sym = content[idx:i+1]
                sym = re.sub(r'^\(symbol\s+"[^"]*"', f'(symbol "{new_name}"', sym)
                return sym
        i += 1
    return None

# But library files use \n not \r\n - we need to convert
def convert_newlines(sym):
    return re.sub(r'(?<!\r)\n', '\r\n', sym)

r_sym = convert_newlines(get_sym(dev_text, 'R', 'Device:R'))
led_sym = convert_newlines(get_sym(dev_text, 'LED', 'Device:LED'))
print(f'R sym: {len(r_sym)} bytes, ends: {repr(r_sym[-20:])}')
print(f'LED sym: {len(led_sym)} bytes')

# Now rebuild header with new UUID and title
W = 10000
def nu():
    return str(uuid.uuid4()).upper()
proj_uuid = nu()

# Build the content by replacing sections
# Keep everything before lib_symbols, replacing UUID and title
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

# Find sheet_instances in template
sheet_start = text.index('(sheet_instances')
i = sheet_start
depth = 0
while i < len(text):
    if text[i] == '(': depth += 1
    elif text[i] == ')':
        depth -= 1
        if depth == 0:
            sheet_end = i + 1
            break
    i += 1

sheet_inst = (
f'\t(sheet_instances\r\n'
f'\t\t(path "/{proj_uuid}" (page "1"))\r\n'
f'\t)\r\n'
)

# Build symbols, wires, labels
r_x, r_y = 200, 150
led_x, led_y = 260, 150
gnd_x, gnd_y = 260, 180
lbl_x, lbl_y = 140, 150

content = header
content += '(lib_symbols\r\n'
content += gnd_sym + '\r\n'
content += r_sym + '\r\n'
content += led_sym + '\r\n'
content += ')\r\n'

# Wires
content += f'\t(wire (pts (xy {lbl_x*W} {lbl_y*W}) (xy {r_x*W} {r_y*W})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
content += f'\t(wire (pts (xy {r_x*W} {(r_y+5.08)*W}) (xy {led_x*W} {(led_y-2.54)*W})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
content += f'\t(wire (pts (xy {led_x*W} {(led_y+2.54)*W}) (xy {gnd_x*W} {gnd_y*W})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'

# Label
content += f'\t(label "Arduino_D13" (at {lbl_x*W} {lbl_y*W} 0) (fields_autoplaced yes) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{nu()}"))\r\n'

# Symbol R1
content += (
f'\t(symbol\r\n'
f'\t\t(lib_id "Device:R")\r\n'
f'\t\t(at {r_x*W} {r_y*W} 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "{nu()}")\r\n'
f'\t\t(property "Reference" "R1" (at {r_x*W} {(r_y-5.08)*W} 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Value" "220" (at {r_x*W} {(r_y+5.08)*W} 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Footprint" "" (at {r_x*W} {r_y*W} 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Datasheet" "~" (at {r_x*W} {r_y*W} 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(pin "1" (uuid "{nu()}"))\r\n'
f'\t\t(pin "2" (uuid "{nu()}"))\r\n'
f'\t\t(instances (path "/{proj_uuid}" (reference "R1") (unit 1)))\r\n'
f'\t)\r\n'
)

# Symbol D1
content += (
f'\t(symbol\r\n'
f'\t\t(lib_id "Device:LED")\r\n'
f'\t\t(at {led_x*W} {led_y*W} 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "{nu()}")\r\n'
f'\t\t(property "Reference" "D1" (at {led_x*W} {(led_y-5.08)*W} 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Value" "LED" (at {led_x*W} {(led_y+5.08)*W} 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Footprint" "" (at {led_x*W} {led_y*W} 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Datasheet" "" (at {led_x*W} {led_y*W} 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(pin "1" (uuid "{nu()}"))\r\n'
f'\t\t(pin "2" (uuid "{nu()}"))\r\n'
f'\t\t(instances (path "/{proj_uuid}" (reference "D1") (unit 1)))\r\n'
f'\t)\r\n'
)

# Symbol GND
content += (
f'\t(symbol\r\n'
f'\t\t(lib_id "power:GND")\r\n'
f'\t\t(at {gnd_x*W} {gnd_y*W} 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "{nu()}")\r\n'
f'\t\t(property "Reference" "#PWR1" (at {gnd_x*W} {(gnd_y+3.81)*W} 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Value" "GND" (at {gnd_x*W} {(gnd_y-3.81)*W} 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Footprint" "" (at {gnd_x*W} {gnd_y*W} 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Datasheet" "" (at {gnd_x*W} {gnd_y*W} 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(pin "1" (uuid "{nu()}"))\r\n'
f'\t\t(instances (path "/{proj_uuid}" (reference "#PWR1") (unit 1)))\r\n'
f'\t)\r\n'
)

# Sheet instances
content += sheet_inst
content += ')\r\n'

# Validate parens
depth = 0
for i, c in enumerate(content):
    if c == '(': depth += 1
    elif c == ')':
        depth -= 1
        if depth < 0:
            print(f'ERROR: extra ) at {i}')
if depth != 0:
    print(f'ERROR: depth={depth}')
else:
    print(f'Parens OK, {len(content)} bytes')

# Check all newlines are CRLF
if '\n' in content and '\r\n' not in content:
    print('WARNING: LF-only newlines found')
elif '\r\n' in content:
    # Check for any stray LF without CR
    lf_positions = []
    for i, c in enumerate(content):
        if c == '\n':
            if i == 0 or content[i-1] != '\r':
                lf_positions.append(i)
    if lf_positions:
        print(f'WARNING: {len(lf_positions)} stray LF without CR at positions: {lf_positions[:10]}')

with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'wb') as f:
    f.write(content.encode('utf-8'))
print('Written my-board.kicad_sch')
