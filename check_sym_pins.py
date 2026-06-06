with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

idx = dev.index('(symbol "R"')
depth = 0
i = idx
while i < len(dev):
    if dev[i] == '(': depth += 1
    elif dev[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = dev[idx:i+1]
            break
    i += 1

# Find pin sections by looking for '(pin passive line'
search_pos = 0
pin_num = 0
while True:
    pi = r_sym.find('(pin passive line', search_pos)
    if pi < 0:
        break
    # Find the matching closing paren
    depth = 0
    j = pi
    while j < len(r_sym):
        if r_sym[j] == '(': depth += 1
        elif r_sym[j] == ')':
            depth -= 1
            if depth == 0:
                pin_section = r_sym[pi:j+1]
                # Extract number and at
                num_match = __import__('re').search(r'\(number "(\d+)"', pin_section)
                at_match = __import__('re').search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', pin_section)
                if num_match and at_match:
                    print(f'Pin {num_match.group(1)}: at ({at_match.group(1)}, {at_match.group(2)}) rot {at_match.group(3)}')
                    print(f'  Full: {repr(pin_section[:100])}...')
                break
        j += 1
    search_pos = j + 1
    pin_num += 1
    if pin_num >= 10:
        break
