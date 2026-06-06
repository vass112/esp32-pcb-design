# Start with the working template, add just ONE new component
with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    data = f.read()
t = data.decode('utf-8')

import uuid
def nu():
    return str(uuid.uuid4()).upper()

# Find the appropriate insertion point - before sheet_instances
si = t.index('(sheet_instances')
# Find the previous newline
prev_nl = t.rfind('\n', 0, si)

# Add a simple GND symbol at some position
gnd_uuid = nu()
new_gnd = (
f'\t(symbol\r\n'
f'\t\t(lib_id "power:GND")\r\n'
f'\t\t(at 10000000 10000000 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "{gnd_uuid}")\r\n'
f'\t\t(property "Reference" "#PWR99" (at 10000000 10038100 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Value" "GND" (at 10000000 9961900 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Footprint" "" (at 10000000 10000000 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Datasheet" "" (at 10000000 10000000 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(pin "1" (uuid "{nu()}"))\r\n'
f'\t\t(instances (path "/0d35483a-0b12-46cc-b9f2-896fd6831779" (reference "#PWR99") (unit 1)))\r\n'
f'\t)\r\n'
)

result = t[:si] + new_gnd + t[si:]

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

# symbol_instances section is optional, skip it

open('C:/Users/DELL/my-board/test_work.sch', 'wb').write(result.encode('utf-8'))
print('Written')
