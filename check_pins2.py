with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

# Find R symbol
idx = dev.index('(symbol "R"')
depth = 0
i = idx
while i < len(dev):
    if dev[i] == '(': depth += 1
    elif dev[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = dev[idx:i+1]
            # Show only the first 2000 chars
            print(r_sym[:2000])
            break
    i += 1
