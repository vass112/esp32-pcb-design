with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    content = f.read().decode('utf-8')

# Find Device:R in lib_symbols
idx = content.index('Device:R"', 0, 5000)  # only look in first 5000 chars (lib_symbols)
# show the full symbol
depth = 0
start = content.rindex('(symbol', 0, idx)
i = start
while i < len(content):
    if content[i] == '(': depth += 1
    elif content[i] == ')':
        depth -= 1
        if depth == 0:
            print(content[start:i+1])
            break
    i += 1
