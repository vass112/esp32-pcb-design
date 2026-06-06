with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    c = f.read().decode('utf-8')

# Find Device:R lib symbol
idx = c.index('(symbol "Device:R"')
depth = 0
i = idx
while i < len(c):
    if c[i] == '(': depth += 1
    elif c[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = c[idx:i+1]
            break
    i += 1

# Find and print pin sections
pos = 0
while True:
    pi = r_sym.find('(pin passive line', pos)
    if pi < 0: break
    depth = 0
    j = pi
    while j < len(r_sym):
        if r_sym[j] == '(': depth += 1
        elif r_sym[j] == ')':
            depth -= 1
            if depth == 0:
                sec = r_sym[pi:j+1]
                import re
                at_m = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', sec)
                num_m = re.search(r'\(number "(\d+)"', sec)
                print(f'Pin {num_m.group(1) if num_m else "?"}: at ({at_m.group(1) if at_m else "?"}, {at_m.group(2) if at_m else "?"}) rot {at_m.group(3) if at_m else "?"}')
                pos = j + 1
                break
        j += 1
