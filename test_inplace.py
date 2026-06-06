import uuid

p = open('C:/Users/DELL/my-board/test_work.sch', 'rb').read()
t = p.decode('utf-8')

W = 10000
def nu():
    return str(uuid.uuid4()).upper()
proj = 'CCCCCCCC-CCCC-CCCC-CCCC-CCCCCCCCCCCC'

# Find lib_symbols end
ls = t.index('(lib_symbols')
depth = 0
i = ls
while i < len(t):
    if t[i] == '(': depth += 1
    elif t[i] == ')':
        depth -= 1
        if depth == 0:
            le = i + 1
            break
    i += 1

# Find sheet_instances
si = t.index('(sheet_instances')
depth = 0
i = si
while i < len(t):
    if t[i] == '(': depth += 1
    elif t[i] == ')':
        depth -= 1
        if depth == 0:
            se = i + 1
            break
    i += 1

r_x, r_y = 200, 150
led_x, led_y = 260, 150
gnd_x, gnd_y = 260, 180
lbl_x, lbl_y = 140, 150

new_middle = (
    f'\t(wire (pts (xy {lbl_x*W} {lbl_y*W}) (xy {r_x*W} {r_y*W})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
    f'\t(wire (pts (xy {r_x*W} {(r_y+5.08)*W}) (xy {led_x*W} {(led_y-2.54)*W})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
    f'\t(wire (pts (xy {led_x*W} {(led_y+2.54)*W}) (xy {gnd_x*W} {gnd_y*W})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
    f'\t(label "Arduino_D13" (at {lbl_x*W} {lbl_y*W} 0) (fields_autoplaced yes) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{nu()}"))\r\n'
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
    f'\t\t(instances (path "/{proj}" (reference "R1") (unit 1)))\r\n'
    f'\t)\r\n'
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
    f'\t\t(instances (path "/{proj}" (reference "D1") (unit 1)))\r\n'
    f'\t)\r\n'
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
    f'\t\t(instances (path "/{proj}" (reference "#PWR1") (unit 1)))\r\n'
    f'\t)\r\n'
)

# Add Device:R and Device:LED symbols to lib_symbols
# Read from library and embed them
with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev_data = f.read().decode('utf-8')

import re
def get_and_rename(lib_text, old_name, new_name):
    idx = lib_text.index(f'(symbol "{old_name}"')
    depth = 0
    i = idx
    while i < len(lib_text):
        if lib_text[i] == '(': depth += 1
        elif lib_text[i] == ')':
            depth -= 1
            if depth == 0:
                sym = lib_text[idx:i+1]
                sym = re.sub(r'^\(symbol\s+"[^"]*"', f'(symbol "{new_name}"', sym)
                # Convert LF to CRLF
                sym = sym.replace('\n', '\r\n')
                return sym
        i += 1
    return None

r_sym = get_and_rename(dev_data, 'R', 'Device:R')
led_sym = get_and_rename(dev_data, 'LED', 'Device:LED')

# Insert R and LED symbol definitions before closing of lib_symbols
insert_pos = le - 1  # before the closing )
new_lib = t[:insert_pos] + r_sym + '\r\n' + led_sym + '\r\n' + t[insert_pos:le]

# Update lib_end position
le = insert_pos + len(r_sym) + 2 + len(led_sym) + 2 + 1  # +2 for \r\n each, +1 for )

result = new_lib + new_middle + t[si:]

# Update UUID references
result = result.replace('0d35483a-0b12-46cc-b9f2-896fd6831779', proj)

# Validate parens
depth = 0
for c in result:
    if c == '(': depth += 1
    elif c == ')':
        depth -= 1
        if depth < 0:
            print('ERROR: extra )')
            break
if depth != 0:
    print(f'ERROR: depth={depth}')
else:
    print(f'OK: {len(result)} bytes')

open('C:/Users/DELL/my-board/test_work.sch', 'wb').write(result.encode('utf-8'))
print('Written test_work.sch')
