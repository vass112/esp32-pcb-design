# Compare Device:R extracted from library vs Connector_Generic from template
with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    my_sch = f.read().decode('utf-8')

# Find Device:R in lib_symbols
r_idx = my_sch.index('(symbol "Device:R"')
depth = 0
i = r_idx
while i < len(my_sch):
    if my_sch[i] == '(': depth += 1
    elif my_sch[i] == ')':
        depth -= 1
        if depth == 0:
            r_def = my_sch[r_idx:i+1]
            break
    i += 1

# Find a template lib symbol for comparison
with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Extract the first symbol from template lib_symbols (should be the connector)
ls_start = tpl.index('(lib_symbols')
# Find first (symbol after ls_start
conn_start = tpl.index('(symbol', ls_start)
depth = 0
i = conn_start
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            conn_def = tpl[conn_start:i+1]
            break
    i += 1

print('=== Device:R (from library) ===')
print(r_def[:200])
print('...')
print(f'Length: {len(r_def)}')
print()

print('=== Connector (from template) ===')
print(conn_def[:200])
print('...')
print(f'Length: {len(conn_def)}')
print()

# Check specific attributes
for attr in ['(power)', '(exclude_from_sim', '(pin_names', '(pin_numbers']:
    print(f'Device:R has {attr}: {attr in r_def}')
    print(f'Connector has {attr}: {attr in conn_def}')
