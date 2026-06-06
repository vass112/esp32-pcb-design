with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Find power:+5V instance - use search for 'lib_id "power' 
idx = tpl.index('(lib_id "power:+5V"')
sym_start = tpl.rindex('(symbol', 0, idx)
depth = 0
i = sym_start
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            print('=== Template +5V instance ===')
            print(tpl[sym_start:i+1])
            print(f'Length: {i+1-sym_start}')
            break
    i += 1

with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    mine = f.read().decode('utf-8')
    
idx2 = mine.index('(lib_id "Device:R"')
sym_start2 = mine.rindex('(symbol', 0, idx2)
depth2 = 0
i2 = sym_start2
while i2 < len(mine):
    if mine[i2] == '(': depth2 += 1
    elif mine[i2] == ')':
        depth2 -= 1
        if depth2 == 0:
            print('=== My R1 instance ===')
            print(mine[sym_start2:i2+1])
            print(f'Length: {i2+1-sym_start2}')
            break
    i2 += 1
