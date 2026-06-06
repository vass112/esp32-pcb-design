with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    content = f.read().decode('utf-8')

# Find the Device:R symbol in lib_symbols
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

# Find Device:R in lib_symbols
r_idx = ls_section.index('Device:R')
# Go back to find symbol start
sym_start = ls_section.rindex('(symbol', 0, r_idx)
depth = 0
i = sym_start
while i < len(ls_section):
    if ls_section[i] == '(': depth += 1
    elif ls_section[i] == ')':
        depth -= 1
        if depth == 0:
            r_def = ls_section[sym_start:i+1]
            # Find all pins - print raw pin sections
            import re
            for m in re.finditer(r'\(pin passive line(.*?)\(number "(\d+)"', r_def, re.DOTALL):
                pin_section = m.group(0)
                pin_num = m.group(2)
                at_match = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', pin_section)
                if at_match:
                    print(f'Pin {pin_num}: at ({at_match.group(1)}, {at_match.group(2)}) rot {at_match.group(3)}')
            break
    i += 1
