with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    my_data = f.read()
with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl_data = f.read()

print(f'My file: {len(my_data)} bytes')
print(f'Template file: {len(tpl_data)} bytes')

# Check header differences
for i in range(min(400, len(my_data), len(tpl_data))):
    if my_data[i] != tpl_data[i]:
        print(f'First difference at byte {i}')
        start = max(0, i-40)
        end = min(len(my_data), i+40)
        print(f'My: {my_data[start:end]}')
        print(f'Tpl: {tpl_data[start:end]}')
        break
else:
    print('Headers match for first 400 bytes')
    
# Check if the issue is a different version number
my_str = my_data[:2000].decode('utf-8', errors='replace')
tpl_str = tpl_data[:2000].decode('utf-8', errors='replace')
print('\nMy header:')
print(my_str[:200])
print('\nTpl header:')
print(tpl_str[:200])
