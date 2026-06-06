with open('C:/Users/DELL/my-board/test_label.kicad_sch', 'rb') as f:
    data = f.read().decode('utf-8')

print('Len:', len(data))
print('MY_TEST found:', 'MY_TEST' in data)
print('Has older content:', 'TEST_LABEL' in data)
print('Has older content:', 'OTHER_LABEL' in data)
# Find labels
import re
for m in re.finditer(r'\(label "([^"]*)"', data):
    print(f'  Label: {m.group(1)} at pos {m.start()}')
