import uuid
proj_uuid = str(uuid.uuid4()).upper()

with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

def extract_sym(text, name):
    idx = text.index(f'(symbol "{name}"')
    depth = 0
    i = idx
    while i < len(text):
        if text[i] == '(': depth += 1
        elif text[i] == ')':
            depth -= 1
            if depth == 0:
                return text[idx:i+1]
        i += 1
    return None

gnd_sym = extract_sym(tpl, 'power:GND')

content = (
f'(kicad_sch\r\n'
f'\t(version 20231120)\r\n'
f'\t(generator "eeschema")\r\n'
f'\t(generator_version "8.0")\r\n'
f'\t(uuid "{proj_uuid}")\r\n'
f'\t(paper "A4")\r\n'
f'\t(title_block\r\n'
f'\t\t(title "Label Test")\r\n'
f'\t\t(date "2026-06-07")\r\n'
f'\t)\r\n'
f'(lib_symbols\r\n'
f'{gnd_sym}\r\n'
f')\r\n'
# Test 1: Label on a wire
f'\t(label "TEST_LABEL"\r\n'
f'\t\t(at 50.8 50.8 0)\r\n'
f'\t\t(fields_autoplaced yes)\r\n'
f'\t\t(effects\r\n'
f'\t\t\t(font\r\n'
f'\t\t\t\t(size 1.27 1.27)\r\n'
f'\t\t\t)\r\n'
f'\t\t\t(justify left bottom)\r\n'
f'\t\t)\r\n'
f'\t\t(uuid "{str(uuid.uuid4()).upper()}")\r\n'
f'\t)\r\n'
# Wire at same position as label
f'\t(wire (pts (xy 50.8 50.8) (xy 100 50.8)) (stroke (width 0) (type solid)) (uuid "{str(uuid.uuid4()).upper()}"))\r\n'
# Test 2: Label NOT on wire
f'\t(label "OTHER_LABEL"\r\n'
f'\t\t(at 50.8 80 0)\r\n'
f'\t\t(fields_autoplaced yes)\r\n'
f'\t\t(effects\r\n'
f'\t\t\t(font\r\n'
f'\t\t\t\t(size 1.27 1.27)\r\n'
f'\t\t\t)\r\n'
f'\t\t\t(justify left bottom)\r\n'
f'\t\t)\r\n'
f'\t\t(uuid "{str(uuid.uuid4()).upper()}")\r\n'
f'\t)\r\n'
# GND component
f'\t(symbol\r\n'
f'\t\t(lib_id "power:GND")\r\n'
f'\t\t(at 100 50.8 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(exclude_from_sim no)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "{str(uuid.uuid4()).upper()}")\r\n'
f'\t\t(property "Reference" "#PWR1" (at 100 45.72 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Value" "GND" (at 100 55.88 0) (effects (font (size 1.27 1.27))))\r\n'
f'\t\t(property "Footprint" "" (at 100 50.8 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(property "Datasheet" "" (at 100 50.8 0) (effects (font (size 1.27 1.27)) (hide yes)))\r\n'
f'\t\t(pin "1" (uuid "{str(uuid.uuid4()).upper()}"))\r\n'
f'\t\t(instances\r\n'
f'\t\t\t(project "my-board"\r\n'
f'\t\t\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t\t\t(reference "#PWR1")\r\n'
f'\t\t\t\t\t(unit 1)\r\n'
f'\t\t\t\t)\r\n'
f'\t\t\t)\r\n'
f'\t\t)\r\n'
f'\t)\r\n'
# sheet_instances
f'\t(sheet_instances\r\n'
f'\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t(page "1")\r\n'
f'\t\t)\r\n'
f'\t)\r\n'
f')\r\n'
)

with open('C:/Users/DELL/my-board/test_label.kicad_sch', 'wb') as f:
    f.write(content.encode('utf-8'))
print(f'Written {len(content)} bytes')
