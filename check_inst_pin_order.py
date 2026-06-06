import re

with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    c = f.read().decode('utf-8')

# Find R1 instance section
idx = c.index('(lib_id "Device:R")')
# Go back to find the start of the containing (symbol ...)
sym_start = c.rindex('\t(symbol', 0, idx)

depth = 0
i = sym_start
while i < len(c):
    if c[i] == '(': depth += 1
    elif c[i] == ')':
        depth -= 1
        if depth == 0:
            r1_sec = c[sym_start:i+1]
            break
    i += 1

print("R1 instance section:")
print(r1_sec)
