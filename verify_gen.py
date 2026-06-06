with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    c = f.read().decode('utf-8')

# Find the wire at R1 pin1
idx1 = c.find('(wire (pts (xy 71.12 115.57)')
depth=0
i=idx1
while i < len(c):
    if c[i]=='(': depth+=1
    elif c[i]==')':
        depth-=1
        if depth==0:
            print('Wire 1:', repr(c[idx1:i+1]))
            break
    i+=1

# Find label
idx2 = c.find('label "Arduino_D13"')
depth=0
i=idx2
while i < len(c):
    if c[i]=='(': depth+=1
    elif c[i]==')':
        depth-=1
        if depth==0:
            print('Label:', repr(c[idx2-1:i+1]))
            break
    i+=1

# Count wires
wire_count = 0
pos = 0
while True:
    wpos = c.find('\n\t(wire', pos)
    if wpos < 0: break
    wire_count += 1
    pos = wpos + 1
print(f'Total wires: {wire_count}')

# List all wires
print('\nAll wires:')
pos = 0
while True:
    wpos = c.find('\n\t(wire', pos)
    if wpos < 0: break
    depth=0
    i=wpos
    while i < len(c):
        if c[i]=='(': depth+=1
        elif c[i]==')':
            depth-=1
            if depth==0:
                print(f'  {repr(c[wpos+1:i+1])}')
                break
        i+=1
    pos = wpos+1
