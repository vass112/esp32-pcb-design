import re
with open('C:/Users/DELL/my-board/my-board.kicad_sch') as f:
    d = f.read()
path = re.search(r'\(path "/([^"]+)"', d)
print(path.group(1) if path else 'NOT FOUND')
# Also get header UUID
uuid_in_file = re.search(r'uuid "([^"]+)"', d)
print('Header UUID:', uuid_in_file.group(1) if uuid_in_file else 'NOT FOUND')
# Count unique UUIDs
uuids = re.findall(r'"([0-9a-f-]{36})"', d, re.I)
print(f'Total UUIDs: {len(uuids)}')
print(f'Unique: {len(set(uuids))}')
print(f'First few: {uuids[:5]}')
