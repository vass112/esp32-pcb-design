import uuid, re
proj_uuid = str(uuid.uuid4()).upper()

with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

idx = dev.index('(symbol "R"')
depth = 0
i = idx
while i < len(dev):
    if dev[i] == '(': depth += 1
    elif dev[i] == ')':
        depth -= 1
        if depth == 0:
            r_sym = dev[idx:i+1]
            r_sym = re.sub(r'^\(symbol\s+"[^"]*"', '(symbol "Device:R"', r_sym)
            r_sym = r_sym.replace('\n', '\r\n')
            break
    i += 1

# Also need GND from template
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
f'\t\t(title "Pin Label Test")\r\n'
f'\t\t(date "2026-06-07")\r\n'
f'\t)\r\n'
f'(lib_symbols\r\n'
f'{r_sym}\r\n'
f'{gnd_sym}\r\n'
f')\r\n'
# R1 at (50.8, 50.8) -> pin1 at (50.8, 54.61)
f'\t(symbol\r\n'
f'\t\t(lib_id "Device:R")\r\n'
f'\t\t(at 50.8 50.8 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(exclude_from_sim no)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "{str(uuid.uuid4()).upper()}")\r\n'
f'\t\t(property "Reference" "R1"\r\n'
f'\t\t\t(at 50.8 45.72 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)))\r\n'
f'\t\t)\r\n'
f'\t\t(property "Value" "220"\r\n'
f'\t\t\t(at 50.8 55.88 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)))\r\n'
f'\t\t)\r\n'
f'\t\t(property "Footprint" ""\r\n'
f'\t\t\t(at 50.8 50.8 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)) (hide yes))\r\n'
f'\t\t)\r\n'
f'\t\t(property "Datasheet" "~"\r\n'
f'\t\t\t(at 50.8 50.8 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)) (hide yes))\r\n'
f'\t\t)\r\n'
f'\t\t(pin "1" (uuid "{str(uuid.uuid4()).upper()}"))\r\n'
f'\t\t(pin "2" (uuid "{str(uuid.uuid4()).upper()}"))\r\n'
f'\t\t(instances\r\n'
f'\t\t\t(project "my-board"\r\n'
f'\t\t\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t\t\t(reference "R1")\r\n'
f'\t\t\t\t\t(unit 1)\r\n'
f'\t\t\t\t)\r\n'
f'\t\t\t)\r\n'
f'\t\t)\r\n'
f'\t)\r\n'
# Label at R1 pin1
f'\t(label "ARDUINO_D13"\r\n'
f'\t\t(at 50.8 54.61 0)\r\n'
f'\t\t(fields_autoplaced yes)\r\n'
f'\t\t(effects (font (size 1.27 1.27)) (justify left bottom))\r\n'
f'\t\t(uuid "{str(uuid.uuid4()).upper()}")\r\n'
f'\t)\r\n'
# GND at (50.8, 58.42) -> pin at (50.8, 58.42)
# Wire from R1 pin2 (50.8, 46.99) to GND (50.8, 58.42)
f'\t(symbol\r\n'
f'\t\t(lib_id "power:GND")\r\n'
f'\t\t(at 50.8 58.42 0)\r\n'
f'\t\t(unit 1)\r\n'
f'\t\t(exclude_from_sim no)\r\n'
f'\t\t(in_bom yes)\r\n'
f'\t\t(on_board yes)\r\n'
f'\t\t(dnp no)\r\n'
f'\t\t(uuid "{str(uuid.uuid4()).upper()}")\r\n'
f'\t\t(property "Reference" "#PWR1"\r\n'
f'\t\t\t(at 50.8 53.34 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)) (hide yes))\r\n'
f'\t\t)\r\n'
f'\t\t(property "Value" "GND"\r\n'
f'\t\t\t(at 50.8 63.5 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)))\r\n'
f'\t\t)\r\n'
f'\t\t(property "Footprint" ""\r\n'
f'\t\t\t(at 50.8 58.42 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)) (hide yes))\r\n'
f'\t\t)\r\n'
f'\t\t(property "Datasheet" ""\r\n'
f'\t\t\t(at 50.8 58.42 0)\r\n'
f'\t\t\t(effects (font (size 1.27 1.27)) (hide yes))\r\n'
f'\t\t)\r\n'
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
# Wire from R1 pin2 (50.8, 50.8-3.81=46.99) to GND (50.8, 58.42)
f'\t(wire (pts (xy 50.8 46.99) (xy 50.8 58.42)) (stroke (width 0) (type solid)) (uuid "{str(uuid.uuid4()).upper()}"))\r\n'
f'\t(sheet_instances\r\n'
f'\t\t(path "/{proj_uuid}"\r\n'
f'\t\t\t(page "1")\r\n'
f'\t\t)\r\n'
f'\t)\r\n'
f')\r\n'
)

with open('C:/Users/DELL/my-board/test_pin_label.kicad_sch', 'wb') as f:
    f.write(content.encode('utf-8'))
print(f'Written {len(content)} bytes')
