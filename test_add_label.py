import uuid

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Find first component and add a label at its pin1 position
# First find a symbol instance with at position
idx = tpl.index('(lib_id "')
# Go back to find symbol
sym_start = tpl.rindex('(symbol', 0, idx)
# Find the (at ...)
at_idx = tpl.index('(at ', sym_start)
at_end = tpl.index(')', at_idx)
at_str = tpl[at_idx+4:at_end]
print(f'First component at: {at_str}')

# Find pin1 in lib_symbols for this lib_id
lib_id_start = tpl.index('"', idx+9) + 1
lib_id_end = tpl.index('"', lib_id_start)
lib_id = tpl[lib_id_start:lib_id_end]
print(f'lib_id: {lib_id}')

# Actually let's just add a label at a known position
# First find a good position - look for an existing label's y coord
# Use position (71.12, 44.45) which is label "*D5"
label_y = 44.45
# Find a component with pin at that y
print(f'Target y: {label_y}')

# Insert a new label before sheet_instances
si = tpl.index('(sheet_instances')
# Find previous newline
prev_nl = tpl.rfind('\n', 0, si)

new_label = (
f'\t(label "MY_NEW_LABEL"\r\n'
f'\t\t(at 71.12 {label_y} 0)\r\n'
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

result = tpl[:si] + new_label + tpl[si:]

with open('C:/Users/DELL/my-board/test_add_label.kicad_sch', 'wb') as f:
    f.write(result.encode('utf-8'))
print(f'Written {len(result)} bytes')
