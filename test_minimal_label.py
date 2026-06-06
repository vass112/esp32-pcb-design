import uuid

def nu():
    return str(uuid.uuid4())

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Replace UUID
tpl = tpl.replace('"0d35483a-0b12-46cc-b9f2-896fd6831779"', f'"{nu()}"')

# Put a label at an existing wire endpoint (17.78, 103.948)
# This wire is connected to a pin
si_idx = tpl.index('(sheet_instances')

new_content = (
'\t' + '(label "MY_TEST_LABEL"\r\n'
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

tpl = tpl[:si_idx] + new_content + tpl[si_idx:]

with open('C:/Users/DELL/my-board/test_label.kicad_sch', 'wb') as f:
    f.write(tpl.encode('utf-8'))
print('Written')
