import uuid

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Find the Connector_Generic:Conn_01x15 component instance
idx = tpl.index('(lib_id "Connector_Generic:Conn_01x15"')
sym_start = tpl.rindex('(symbol', 0, idx)
depth = 0
i = sym_start
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            conn_inst = tpl[sym_start:i+1]
            break
    i += 1

print(f'Connector instance length: {len(conn_inst)}')

# Find a label that's at a pin position of this connector
# Label "D4" at (71.12, 46.99) - pin2 of connector at (40.64+30.48, 44.45+2.54) = (71.12, 46.99)
# Get the label
label_idx = tpl.index('(label "D4"')
depth = 0
i = label_idx
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            label_d4 = tpl[label_idx:i+1]
            break
    i += 1

print(f'Label D4:')
print(label_d4)

# Build a minimal file with just the connector + label D4
proj_uuid = str(uuid.uuid4())
header = (
f'(kicad_sch\r\n'
f'\t(version 20231120)\r\n'
f'\t(generator "eeschema")\r\n'
f'\t(generator_version "8.0")\r\n'
f'\t(uuid "{proj_uuid}")\r\n'
f'\t(paper "A4")\r\n'
f'\t(title_block\r\n'
f'\t\t(title "Test")\r\n'
f'\t\t(date "2026-06-07")\r\n'
f'\t)\r\n'
)

# Get the lib_symbols for Connector_Generic:Conn_01x15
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

conn_lib = extract_sym(tpl, 'Connector_Generic:Conn_01x15')

lib_syms = f'(lib_symbols\r\n{conn_lib}\r\n)\r\n'

sheet_inst = (
f'\t(sheet_instances\r\n'
f'\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t(page "1")\r\n'
f'\t\t)\r\n'
f'\t)\r\n'
)

# The label D4 is at (71.12, 46.99) - this is on pin2 of the connector
# But the connector instance in the template references the template's UUID
# I need to replace that UUID
import re
new_inst = conn_inst.replace('"0d35483a-0b12-46cc-b9f2-896fd6831779"', f'"{proj_uuid}"')
new_label = label_d4.replace('"0548dd48-82f0-4dfd-b7c7-8c6d6a53966d"', f'"{str(uuid.uuid4())}"')

content = header + lib_syms + new_inst + '\r\n' + new_label + '\r\n' + sheet_inst + ')\r\n'

# Validate
depth = 0
for i, c in enumerate(content):
    if c == '(': depth += 1
    elif c == ')': depth -= 1
    if depth < 0:
        print(f'Extra ) at {i}')
        break
if depth != 0:
    print(f'Depth: {depth}')
else:
    print(f'OK: {len(content)}')

with open('C:/Users/DELL/my-board/test_direct.kicad_sch', 'wb') as f:
    f.write(content.encode('utf-8'))
print('Written')
