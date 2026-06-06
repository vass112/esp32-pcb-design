import re, json

with open('C:/Users/DELL/my-board/my-board.kicad_sch') as f:
    d = f.read()
m = re.search(r'uuid "([^"]+)"', d)
sch_uuid = m.group(1)
print('SCH UUID:', sch_uuid)

with open('C:/Users/DELL/my-board/my-board.kicad_pro') as f:
    p = json.load(f)
proj_uuid = p['sheets'][0][0]
print('PROJ UUID:', proj_uuid)
print('Match:', sch_uuid == proj_uuid)
