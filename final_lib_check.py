import re

with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    data = f.read().decode('utf-8')

# Find (symbol "R" with nothing after "R" but a quote
# We need to find exactly (symbol "R"<not followed by more chars before quote close>
# Actually, the format is (symbol "R"<newline or space...)
# So we look for (symbol "R" followed by non-alphanumeric

for m in re.finditer(r'\(symbol "R"(?=[^a-zA-Z0-9_])', data):
    print(f'Found at pos {m.start()}')
    print(f'Context: {repr(data[m.start():m.start()+100])}')
    
    # Extract the full symbol
    depth = 0
    i = m.start()
    while i < len(data):
        if data[i] == '(': depth += 1
        elif data[i] == ')':
            depth -= 1
            if depth == 0:
                sym = data[m.start():i+1]
                break
        i += 1
    
    # Find pin sections more carefully - look for number and at fields
    print(f'Full symbol length: {len(sym)}')
    
    # Print EVERY line in the symbol that contains "pin" or "number" or "at"
    for line in sym.split('\n'):
        stripped = line.strip()
        if '"1"' in stripped or '"2"' in stripped or 'at 0' in stripped:
            print(f'  LINE: {stripped}')
    
    # Find pins by looking for (pin passive line ... (number "X") ... (at X Y Z))
    pos = 0
    while True:
        pi = sym.find('(pin ', pos)
        if pi < 0: break
        # Find matching close paren
        depth = 0
        j = pi
        while j < len(sym):
            if sym[j] == '(': depth += 1
            elif sym[j] == ')':
                depth -= 1
                if depth == 0:
                    sec = sym[pi:j+1]
                    num = re.search(r'\(number "(\d+)"', sec)
                    at = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', sec)
                    if num:
                        a = at.group(1) if at else '?'
                        b = at.group(2) if at else '?'
                        print(f'  Pin {num.group(1)} at ({a}, {b})')
                    pos = j + 1
                    break
            j += 1
