with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    data = f.read()
t = data.decode('utf-8')

# Find a GND symbol instance
idx = t.index('(lib_id "power:GND"')
# Go back to find the symbol start
sym_start = t.rindex('(symbol', 0, idx)
# Find the end of this symbol
depth = 0
i = sym_start
while i < len(t):
    if t[i] == '(': depth += 1
    elif t[i] == ')':
        depth -= 1
        if depth == 0:
            sym_end = i + 1
            break
    i += 1

template_gnd_instance = t[sym_start:sym_end]
print('=== Template GND instance ===')
print(template_gnd_instance)
print()
print(f'Length: {len(template_gnd_instance)} bytes')
print()

# Now my generated one
my_gnd = (
f'\t(symbol\r\n'
f'\t\t(lib_id "power:GND")\r\n'
f'\t\t(at 10000000 10000000 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX")\r\n'
f'\t\t(property "Reference" "#PWR99" (at 10000000 10038100 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Value" "GND" (at 10000000 9961900 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Footprint" "" (at 10000000 10000000 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Datasheet" "" (at 10000000 10000000 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(pin "1" (uuid "YYYYYYYY-YYYY-YYYY-YYYY-YYYYYYYYYYYY"))\r\n'
f'\t\t(instances (path "/0d35483a-0b12-46cc-b9f2-896fd6831779" (reference "#PWR99") (unit 1)))\r\n'
f'\t)\r\n'
)

print('=== My GND instance ===')
print(my_gnd)
print()
print(f'Length: {len(my_gnd)} bytes')
