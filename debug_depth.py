import uuid

def nu():
    return str(uuid.uuid4())

proj_uuid = nu()
G = 1.27

r1_x = round(56 * G, 2)
r1_y = round(88 * G, 2)
r1_p1y = round(r1_y + 3*G, 2)
r1_p2y = round(r1_y - 3*G, 2)
d1_x = round(90 * G, 2)
d1_y = r1_p2y
d1_p2x = round(d1_x + 3*G, 2)
d1_p1x = round(d1_x - 3*G, 2)
gnd_x = d1_p1x
gnd_y = round(104 * G, 2)
lbl_x = r1_x
lbl_y = r1_p1y

def make_inst(lib_id, ref, value, x, y, inst_ref, pin_count):
    lines = []
    lines.append(f'\t(symbol')
    lines.append(f'\t\t(lib_id "{lib_id}")')
    lines.append(f'\t\t(at {x} {y} 0)')
    lines.append(f'\t\t(unit 1)')
    lines.append(f'\t\t(exclude_from_sim no)')
    lines.append(f'\t\t(in_bom yes)')
    lines.append(f'\t\t(on_board yes)')
    lines.append(f'\t\t(dnp no)')
    lines.append(f'\t\t(uuid "{nu()}")')
    lines.append(f'\t\t(property "Reference" "{ref}"')
    lines.append(f'\t\t\t(at {x} {round(y + 3*G, 2)} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t\t(property "Value" "{value}"')
    lines.append(f'\t\t\t(at {x} {round(y - 3*G, 2)} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t\t(property "Footprint" ""')
    lines.append(f'\t\t\t(at {x} {y} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t\t(hide yes)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t\t(property "Datasheet" "~"')
    lines.append(f'\t\t\t(at {x} {y} 0)')
    lines.append(f'\t\t\t(effects')
    lines.append(f'\t\t\t\t(font')
    lines.append(f'\t\t\t\t\t(size {G} {G})')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t\t(hide yes)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    for p in range(1, pin_count + 1):
        lines.append(f'\t\t(pin "{p}"')
        lines.append(f'\t\t\t(uuid "{nu()}")')
        lines.append(f'\t\t)')
    lines.append(f'\t\t(instances')
    lines.append(f'\t\t\t(project "my-board"')
    lines.append(f'\t\t\t\t(path "/{proj_uuid}"')
    lines.append(f'\t\t\t\t\t(reference "{inst_ref}")')
    lines.append(f'\t\t\t\t\t(unit 1)')
    lines.append(f'\t\t\t\t)')
    lines.append(f'\t\t\t)')
    lines.append(f'\t\t)')
    lines.append(f'\t)')
    return '\r\n'.join(lines) + '\r\n'

r1 = make_inst('Device:R', 'R1', '220', r1_x, r1_y, 'R1', 2)
d1 = make_inst('Device:LED', 'D1', 'LED', d1_x, d1_y, 'D1', 2)
g1 = make_inst('power:GND', '#PWR1', 'GND', gnd_x, gnd_y, '#PWR1', 1)

w = f'\t(wire (pts (xy {r1_x} {r1_p2y}) (xy {d1_p2x} {d1_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
w += f'\t(wire (pts (xy {d1_p1x} {d1_y}) (xy {gnd_x} {gnd_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'

l = f'\t(label "Arduino_D13"\r\n'
l += f'\t\t(at {lbl_x} {lbl_y} 0)\r\n'
l += f'\t\t(fields_autoplaced yes)\r\n'
l += f'\t\t(effects\r\n'
l += f'\t\t\t(font\r\n'
l += f'\t\t\t\t(size 1.27 1.27)\r\n'
l += f'\t\t\t)\r\n'
l += f'\t\t\t(justify left bottom)\r\n'
l += f'\t\t)\r\n'
l += f'\t\t(uuid "{nu()}")\r\n'
l += f'\t)\r\n'

for name, val in [('r1', r1), ('d1', d1), ('g1', g1), ('w', w), ('l', l)]:
    d = 0
    for c in val:
        if c == '(': d += 1
        elif c == ')': d -= 1
    print(f'{name}: depth={d}')
