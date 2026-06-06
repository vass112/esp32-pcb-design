import re

with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    content = f.read().decode('utf-8')

# Find the Device:R lib symbol
idx = content.index('(symbol "Device:R"')
depth = 0
i = idx
while i < len(content):
    if content[i] == '(': depth += 1
    elif content[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = content[idx:i+1]
            break
    i += 1

print("Device:R lib symbol pins:")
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
                pin_sec = r_sym[pi:j+1]
                num = re.search(r'\(number "(\d+)"', pin_sec).group(1)
                at = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', pin_sec)
                print(f'  Pin {num}: at ({at.group(1)}, {at.group(2)}) rot {at.group(3)}')
                pos = j + 1
                break
        j += 1

# Find R1 instance
print("\nR1 instance:")
inst_idx = content.index('(lib_id "Device:R")')
# Go back to find the start of the symbol
symbol_start = content.rindex('\t(symbol\r\n', 0, inst_idx)
depth = 0
i = symbol_start
while i < len(content):
    if content[i] == '(': depth += 1
    elif content[i] == ')':
        depth -= 1
        if depth == 0:
            r1_inst = content[symbol_start:i+1]
            break
    i += 1

# Show position
at_match = re.search(r'\(at ([\d.]+) ([\d.]+) 0\)', r1_inst)
if at_match:
    x, y = float(at_match.group(1)), float(at_match.group(2))
    print(f'  Position: ({x}, {y})')
    print(f'  Pin 1 at: ({x}, {y + 3.81})')
    print(f'  Pin 2 at: ({x}, {y - 3.81})')

# Show pin instances
print("\n  Pin instances:")
for pin in re.findall(r'\(pin "(\d+)"\s*\n\s*\(uuid "[^"]+"\)\s*\n\s*\)', r1_inst):
    print(f'    Pin {pin}')
