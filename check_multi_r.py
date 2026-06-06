import re

with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym') as f:
    c = f.read()

# Find all symbols containing 'R' in name
print("All symbols with 'R' in name:")
for m in re.finditer(r'\(symbol "R[^"]*"', c):
    print(f'  {m.group()} at pos {m.start()}')

# Find the exact position of (symbol "R"
idx = c.index('(symbol "R"')
print(f'\nExact (symbol "R" at pos {idx}')
print(f'Context: {repr(c[idx:idx+80])}')
