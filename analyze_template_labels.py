with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Find all component positions
import re
components = []
for m in re.finditer(r'\(symbol\s*\n\s+\(lib_id "([^"]+)"\s*\n\s+\(at ([\d.]+) ([\d.]+) (\d+)\)', tpl):
    lib_id = m.group(1)
    x = float(m.group(2))
    y = float(m.group(3))
    components.append((lib_id, x, y))

# Find component at (71.12, ...)
for lib_id, x, y in components:
    if abs(x - 71.12) < 0.01:
        print(f'Component: {lib_id} at ({x}, {y})')

# Also find labels and their positions
print()
print('Labels:')
for m in re.finditer(r'\(label "([^"]+)"\s*\n\s+\(at ([\d.]+) ([\d.]+) (\d+)\)', tpl):
    name = m.group(1)
    x = float(m.group(2))
    y = float(m.group(3))
    print(f'  Label "{name}" at ({x}, {y})')
