import uuid, re

def nu():
    return str(uuid.uuid4())

proj_uuid = nu()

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

gnd_lib = extract_sym(tpl, 'power:GND')

# Get Device:R from library
with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

def get_lib_sym(text, name, new_name):
    idx = text.index(f'(symbol "{name}"')
    depth = 0
    i = idx
    while i < len(text):
        if text[i] == '(': depth += 1
        elif text[i] == ')':
            depth -= 1
            if depth == 0:
                sym = text[idx:i+1]
                sym = re.sub(r'^\(symbol\s+"[^"]*"', f'(symbol "{new_name}"', sym)
                return sym
        i += 1
    return None

r_lib = get_lib_sym(dev, 'R', 'Device:R')

# SWAP the pin numbers in the lib_symbols section
# Pin 1 -> Pin 2, Pin 2 -> Pin 1
def swap_pin_numbers(text):
    # Find all pin sections and swap their numbers
    result = text
    # Find first pin
    pin1_match = re.search(r'\(number "(\d+)"', result)
    if pin1_match and pin1_match.group(1) == '1':
        result = result[:pin1_match.start()] + '(number "SWAP1"' + result[pin1_match.end():]
    # Find second pin
    pin2_match = re.search(r'\(number "(\d+)"', result[pin1_match.end():])
    if pin2_match:
        abs_start = pin1_match.end() + pin2_match.start()
        if pin2_match.group(1) == '2':
            result = result[:abs_start] + '(number "1"' + result[abs_start + len('(number "2"'):]
    # Now find SWAP1 and change to "2"
    swap_match = re.search(r'\(number "SWAP1"', result)
    if swap_match:
        result = result[:swap_match.start()] + '(number "2"' + result[swap_match.end():]
    return result

r_lib = swap_pin_numbers(r_lib)

# Verify
print("Swapped R symbol pins:")
pos = 0
while True:
    pi = r_lib.find('(pin passive line', pos)
    if pi < 0: break
    depth = 0
    j = pi
    while j < len(r_lib):
        if r_lib[j] == '(': depth += 1
        elif r_lib[j] == ')':
            depth -= 1
            if depth == 0:
                sec = r_lib[pi:j+1]
                num = re.search(r'\(number "(\d+)"', sec).group(1)
                at = re.search(r'\(at ([\d.-]+) ([\d.-]+) (\d+)\)', sec)
                print(f'  Pin {num}: at ({at.group(1)}, {at.group(2)})')
                pos = j + 1
                break
        j += 1

# Build lib sections
new_lib_syms = f'(lib_symbols\r\n{gnd_lib}\r\n{r_lib}\r\n)\r\n'

G = 1.27
r1_x = round(56 * G, 2)
r1_y = round(88 * G, 2)
r1_p1y = round(r1_y + 3*G, 2)
r1_p2y = round(r1_y - 3*G, 2)
gnd_x = r1_x
gnd_y = round(104 * G, 2)
lbl_x = r1_x
lbl_y = r1_p1y

def make_inst(lib_id, ref, value, x, y, inst_ref, pin_count):
    result = f'\t(symbol\r\n\t\t(lib_id "{lib_id}")\r\n\t\t(at {x} {y} 0)\r\n\t\t(unit 1)\r\n\t\t(exclude_from_sim no)\r\n\t\t(in_bom yes)\r\n\t\t(on_board yes)\r\n\t\t(dnp no)\r\n\t\t(uuid "{nu()}")\r\n'
    result += f'\t\t(property "Reference" "{ref}"\r\n\t\t\t(at {x} {round(y + 5*G, 2)} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t)\r\n\t\t)\r\n'
    result += f'\t\t(property "Value" "{value}"\r\n\t\t\t(at {x} {round(y - 5*G, 2)} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t)\r\n\t\t)\r\n'
    result += f'\t\t(property "Footprint" ""\r\n\t\t\t(at {x} {y} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t\t(hide yes)\r\n\t\t\t)\r\n\t\t)\r\n'
    result += f'\t\t(property "Datasheet" "~"\r\n\t\t\t(at {x} {y} 0)\r\n\t\t\t(effects\r\n\t\t\t\t(font\r\n\t\t\t\t\t(size {G} {G})\r\n\t\t\t\t)\r\n\t\t\t\t(hide yes)\r\n\t\t\t)\r\n\t\t)\r\n'
    for p in range(1, pin_count + 1):
        result += f'\t\t(pin "{p}"\r\n\t\t\t(uuid "{nu()}")\r\n\t\t)\r\n'
    result += f'\t\t(instances\r\n\t\t\t(project "my-board"\r\n\t\t\t\t(path "/{proj_uuid}"\r\n\t\t\t\t\t(reference "{inst_ref}")\r\n\t\t\t\t\t(unit 1)\r\n\t\t\t\t)\r\n\t\t\t)\r\n\t\t)\r\n\t)\r\n'
    return result

r1_inst = make_inst('Device:R', 'R1', '220', r1_x, r1_y, 'R1', 2)
gnd_inst = make_inst('power:GND', '#PWR1', 'GND', gnd_x, gnd_y, '#PWR1', 1)

w_out = f'\t(wire (pts (xy {r1_x} {r1_p1y}) (xy {round(r1_x + 10*G, 2)} {r1_p1y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'

label_out = f'\t(label "Arduino_D13"\r\n\t\t(at {lbl_x} {lbl_y} 0)\r\n\t\t(fields_autoplaced yes)\r\n\t\t(effects\r\n\t\t\t(font\r\n\t\t\t\t(size 1.27 1.27)\r\n\t\t\t)\r\n\t\t\t(justify left bottom)\r\n\t\t)\r\n\t\t(uuid "{nu()}")\r\n\t)\r\n'

# Replace in template
tb_start = tpl.index('(title_block')
tb_depth = 0
i = tb_start
while i < len(tpl):
    if tpl[i] == '(': tb_depth += 1
    elif tpl[i] == ')':
        tb_depth -= 1
        if tb_depth == 0:
            tb_end = i + 1
            break
    i += 1

new_title = f'\t(title_block\r\n\t\t(title "Swap Pin Test")\r\n\t\t(date "2026-06-07")\r\n\t\t(rev "1.0")\r\n\t)\r\n'

tpl = tpl.replace('"0d35483a-0b12-46cc-b9f2-896fd6831779"', f'"{proj_uuid}"')
tpl = tpl[:tb_start] + new_title + tpl[tb_end:]

ls_start = tpl.index('(lib_symbols')
depth = 0
i = ls_start
while i < len(tpl):
    if tpl[i] == '(': depth += 1
    elif tpl[i] == ')':
        depth -= 1
        if depth == 0:
            ls_end = i + 1
            break
    i += 1

tpl = tpl[:ls_start] + new_lib_syms + tpl[ls_end:]
ls_end = ls_start + len(new_lib_syms)

si_start = tpl.index('(sheet_instances')
new_content = r1_inst + gnd_inst + w_out + label_out
tpl = tpl[:ls_end] + '\r\n' + new_content + tpl[si_start:]

with open('C:/Users/DELL/my-board/test_swap.kicad_sch', 'wb') as f:
    f.write(tpl.encode('utf-8'))
print('Written')

# Run ERC
import subprocess
result = subprocess.run([r'C:\Program Files\KiCad\8.0\bin\kicad-cli.exe', 'sch', 'erc', '-o', r'C:\Users\DELL\my-board\test_swap.rpt', r'C:\Users\DELL\my-board\test_swap.kicad_sch'], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
