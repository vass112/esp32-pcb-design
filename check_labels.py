with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    content = f.read().decode('utf-8')

# Find the label section
import re
label_match = re.search(r'\(label ".*?"[\s\S]*?\)\s*\)', content)
if label_match:
    print("Label found:")
    print(label_match.group())
    print()

# Find all wires
for m in re.finditer(r'\(wire.*?\)', content):
    print("Wire:", m.group())
