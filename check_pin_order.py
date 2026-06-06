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

# Print the pin ORDER in the lib_symbols
print("Pins in ORDER they appear in lib_symbols:")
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
                num = re.search(r'\(number "(\d+)"', sec).group(1)
                at = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', sec)
                print(f'  Pin {num} at ({at.group(1)}, {at.group(2)})')
                pos = j + 1
                break
        j += 1
