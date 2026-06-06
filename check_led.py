with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

idx = dev.index('(symbol "LED"')
depth = 0
i = idx
while i < len(dev):
    if dev[i] == '(': depth += 1
    elif dev[i] == ')':
        depth -= 1
        if depth == 0:
            led_sym = dev[idx:i+1]
            print(led_sym[:3000])
            break
    i += 1
