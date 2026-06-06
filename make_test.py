import uuid, os

def nu():
    return str(uuid.uuid4())

fname = 'C:/Users/DELL/my-board/label_test_simple.kicad_sch'
rptname = 'C:/Users/DELL/my-board/label_test.rpt'

if os.path.exists(fname):
    os.remove(fname)
if os.path.exists(rptname):
    os.remove(rptname)

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Replace UUID
tpl = tpl.replace('"0d35483a-0b12-46cc-b9f2-896fd6831779"', f'"{nu()}"')

# Find a wire endpoint for an unconnected pin - look at wire endpoints
# Let me find a pin with a label near it and place MY label at that wire endpoint
# After the last wire, add our label

si_idx = tpl.index('(sheet_instances')

# Insert MY LABEL at position (17.78, 103.948) which is an EXISTING wire endpoint
label_text = (
'\t(label "MY_TEST_LABEL"\r\n'
'\t\t(at 17.78 103.948 180)\r\n'
'\t\t(fields_autoplaced yes)\r\n'
'\t\t(effects\r\n'
'\t\t\t(font\r\n'
'\t\t\t\t(size 1.27 1.27)\r\n'
'\t\t\t)\r\n'
'\t\t\t(justify right bottom)\r\n'
'\t\t)\r\n'
'\t\t(uuid "' + nu() + '")\r\n'
'\t)\r\n'
)

tpl = tpl[:si_idx] + label_text + tpl[si_idx:]

with open(fname, 'wb') as f:
    f.write(tpl.encode('utf-8'))

# Verify
with open(fname, 'rb') as f:
    data = f.read().decode('utf-8')
print('Len:', len(data))
print('MY_TEST found:', 'MY_TEST' in data)
