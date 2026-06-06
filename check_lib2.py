with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    content = f.read().decode('utf-8')

# Find the lib_symbols section
ls_idx = content.index('(lib_symbols')
depth = 0
i = ls_idx
while i < len(content):
    if content[i] == '(': depth += 1
    elif content[i] == ')':
        depth -= 1
        if depth == 0:
            ls_section = content[ls_idx:i+1]
            break
    i += 1

# Find Device:R within lib_symbols
idx = ls_section.index('Device:R')
depth = 0
start = ls_section.rindex('(symbol', 0, idx)
i = start
while i < len(ls_section):
    if ls_section[i] == '(': depth += 1
    elif ls_section[i] == ')':
        depth -= 1
        if depth == 0:
            r_def = ls_section[start:i+1]
            # Find pin definitions
            for pin_name in ['"1"', '"2"']:
                pi = r_def.index(('(pin passive line'))
                depth2 = 0
                j = pi
                while j < len(r_def):
                    if r_def[j] == '(': depth2 += 1
                    elif r_def[j] == ')':
                        depth2 -= 1
                        if depth2 == 0:
                            print('Pin:', r_def[pi:j+1].replace('\r\n', '\n'))
                            break
                    j += 1
                r_def = r_def[j+1:]
            break
    i += 1
