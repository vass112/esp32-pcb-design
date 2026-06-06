with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    content = f.read().decode('utf-8')

# Find R1 instance
idx = content.index('(lib_id "Device:R"')
# Go back to find the enclosing symbol
sym_start = content.rindex('(symbol', 0, idx)
# Show from symbol start for 600 chars
print(content[sym_start:min(sym_start+600, len(content))])
print()
print('---')
# Also show label area
lidx = content.index('Arduino_D13')
print(content[max(0,lidx-50):lidx+200])
