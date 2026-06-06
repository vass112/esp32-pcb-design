G = 1.27
r1_x = round(56 * G, 2)
r1_y = round(88 * G, 2)
r1_p1y = round(r1_y + 3*G, 2)
lbl_x = round(r1_x + 6*G, 2)
lbl_y = r1_p1y

print(f'G: {G}')
print(f'r1_x: {r1_x} (56*1.27 = {56*G})')
print(f'r1_y: {r1_y} (88*1.27 = {88*G})')
print(f'r1_p1y: {r1_p1y} (r1_y+3*G = {r1_y+3*G})')
print(f'lbl_x: {lbl_x} (r1_x+6*G = {r1_x+6*G})')
print(f'lbl_y: {lbl_y} (=r1_p1y)')
print()
print(f'Wire from ({r1_x}, {r1_p1y}) to ({lbl_x}, {lbl_y})')
print(f'Label at ({lbl_x}, {lbl_y})')
print()

# Check if wire endpoints are on grid
for v in [r1_x, r1_y, r1_p1y, lbl_x, lbl_y]:
    g = round(v / G, 1)
    print(f'{v} / {G} = {g} (round = {round(g)})')
