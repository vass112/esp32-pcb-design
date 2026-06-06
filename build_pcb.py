"""Build complete KiCad project: schematic + PCB + BOM"""
import uuid, re, json, subprocess

def nu():
    return str(uuid.uuid4())

PROJ_DIR = 'C:/Users/DELL/my-board'
SCH_FILE = f'{PROJ_DIR}/my-board.kicad_sch'
PCB_FILE = f'{PROJ_DIR}/my-board.kicad_pcb'
PROJ_FILE = f'{PROJ_DIR}/my-board.kicad_pro'
PROJ_UUID = nu()

G = 1.27

def find_matching(text, start):
    depth, i = 0, start
    while i < len(text):
        if text[i] == '(': depth += 1
        elif text[i] == ')':
            depth -= 1
            if depth == 0: return text[start:i+1]
        i += 1
    return text[start:]

# =========== 1. SCHEMATIC ===========
with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

def get_lib_sym(text, name, new_name):
    idx = text.index(f'(symbol "{name}"')
    sym = find_matching(text, idx)
    return re.sub(r'^\(symbol "([^"]*)"', f'(symbol "{new_name}"', sym)

with open('C:/Program Files/KiCad/8.0/share/kicad/symbols/Device.kicad_sym', 'rb') as f:
    dev = f.read().decode('utf-8')

gnd_lib = get_lib_sym(tpl, 'power:GND', 'power:GND')
r_lib = get_lib_sym(dev, 'R', 'Device:R')
led_lib = get_lib_sym(dev, 'LED', 'Device:LED')

r1_x, r1_y = round(56*G,2), round(88*G,2)
r1_p1y = round(r1_y + 3*G,2)
r1_p2y = round(r1_y - 3*G,2)
d1_x, d1_y = round(90*G,2), r1_p2y
d1_p2x = round(d1_x + 3*G,2)
d1_p1x = round(d1_x - 3*G,2)
gnd_x, gnd_y = d1_p1x, round(104*G,2)
lbl_x, lbl_y = r1_x, r1_p1y

R1_FP_FULL = 'Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal'
D1_FP_FULL = 'LED_THT:LED_D5.0mm'
R1_FP_LIB = 'Resistor_THT'
R1_FP_NAME = 'R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal'
D1_FP_LIB = 'LED_THT'
D1_FP_NAME = 'LED_D5.0mm'

def make_inst(lib_id, ref, value, x, y, pin_count, footprint=''):
    s = f'\t(symbol\r\n\t\t(lib_id "{lib_id}")\r\n\t\t(at {x} {y} 0)\r\n\t\t(unit 1)\r\n\t\t(in_bom yes)\r\n\t\t(on_board yes)\r\n\t\t(dnp no)\r\n\t\t(uuid "{nu()}")\r\n'
    s += f'\t\t(property "Reference" "{ref}"\r\n\t\t\t(at {x} {round(y+5*G,2)} 0)\r\n\t\t\t(effects (font (size {G} {G})))\r\n\t\t)\r\n'
    s += f'\t\t(property "Value" "{value}"\r\n\t\t\t(at {x} {round(y-5*G,2)} 0)\r\n\t\t\t(effects (font (size {G} {G})))\r\n\t\t)\r\n'
    s += f'\t\t(property "Footprint" "{footprint}"\r\n\t\t\t(at {x} {y} 0)\r\n\t\t\t(effects (font (size {G} {G})) (hide yes))\r\n\t\t)\r\n'
    s += f'\t\t(property "Datasheet" "~"\r\n\t\t\t(at {x} {y} 0)\r\n\t\t\t(effects (font (size {G} {G})) (hide yes))\r\n\t\t)\r\n'
    for p in range(1, pin_count + 1):
        s += f'\t\t(pin "{p}" (uuid "{nu()}"))\r\n'
    s += f'\t\t(instances\r\n\t\t\t(project "my-board"\r\n\t\t\t\t(path "/{PROJ_UUID}"\r\n\t\t\t\t\t(reference "{ref}")\r\n\t\t\t\t\t(unit 1)\r\n\t\t\t\t)\r\n\t\t\t)\r\n\t\t)\r\n\t)\r\n'
    return s

insts = ''
insts += make_inst('Device:R', 'R1', '220', r1_x, r1_y, 2, R1_FP_FULL)
insts += make_inst('Device:LED', 'D1', 'LED', d1_x, d1_y, 2, D1_FP_FULL)
insts += make_inst('power:GND', '#PWR1', 'GND', gnd_x, gnd_y, 1)

wires = (
f'\t(wire (pts (xy {lbl_x} {lbl_y}) (xy {round(r1_x+10*G,2)} {r1_p1y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
f'\t(wire (pts (xy {r1_x} {r1_p2y}) (xy {d1_p2x} {d1_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
f'\t(wire (pts (xy {d1_p1x} {d1_y}) (xy {gnd_x} {gnd_y})) (stroke (width 0) (type solid)) (uuid "{nu()}"))\r\n'
)

label = (
f'\t(label "Arduino_D13"\r\n'
f'\t\t(at {lbl_x} {lbl_y} 0)\r\n'
f'\t\t(fields_autoplaced yes)\r\n'
f'\t\t(effects (font (size 1.27 1.27)) (justify left bottom))\r\n'
f'\t\t(uuid "{nu()}")\r\n'
f')\r\n'
)

tpl = tpl.replace('"0d35483a-0b12-46cc-b9f2-896fd6831779"', f'"{PROJ_UUID}"')

tb_idx = tpl.index('(title_block')
tb = find_matching(tpl, tb_idx)
new_title = (
f'\t(title_block\r\n'
f'\t\t(title "LED Blink Circuit")\r\n'
f'\t\t(date "2026-06-07")\r\n'
f'\t\t(rev "1.0")\r\n'
f'\t\t(company "")\r\n'
f'\t\t(comment 1 "Arduino + Resistor + LED")\r\n'
f'\t)'
)
tpl = tpl.replace(tb, new_title)

ls_idx = tpl.index('(lib_symbols')
ls = find_matching(tpl, ls_idx)
new_lib_syms = f'(lib_symbols\r\n{gnd_lib}\r\n{r_lib}\r\n{led_lib}\r\n)\r\n'
tpl = tpl.replace(ls, new_lib_syms)
ls_end = tpl.index('(sheet_instances')

content = insts + wires + label
tpl = tpl[:ls_end] + content + tpl[ls_end:]

with open(SCH_FILE, 'wb') as f:
    f.write(tpl.encode('utf-8'))
print('Schematic written')

# =========== 2. PROJECT FILE ===========
with open(PROJ_FILE, 'r') as f:
    proj = json.load(f)
proj['sheets'] = [[PROJ_UUID, "Root"]]
with open(PROJ_FILE, 'w') as f:
    json.dump(proj, f, indent=2)
print('Project file updated')

# =========== 3. PCB ===========
def read_fp(lib, name):
    with open(f'C:/Program Files/KiCad/8.0/share/kicad/footprints/{lib}.pretty/{name}.kicad_mod', 'rb') as f:
        return f.read().decode('utf-8')

def embed_fp(fp_text, ref, lib_path, x, y, value, angle=0):
    """Embed a .kicad_mod footprint into a PCB file with placement and net assignments."""
    t = fp_text.strip()
    
    # Change footprint name to just the library path (no ref prefix)
    t = re.sub(r'^\(footprint\s+"[^"]*"', f'(footprint "{lib_path}"', t)
    
    # Update Reference property
    t = re.sub(r'(\(property\s+"Reference"\s+")[^"]*(")', rf'\g<1>{ref}\g<2>', t)
    
    # Update Value property
    t = re.sub(r'(\(property\s+"Value"\s+")[^"]*(")', rf'\g<1>{value}\g<2>', t)
    
    # Insert locked, uuid, at after (tags ...) line
    lines = t.split('\n')
    indent = '\t'
    insert_items = [
        f'{indent}(locked no)',
        f'{indent}(uuid "{nu()}")',
        f'{indent}(at {x} {y} {angle})',
    ]
    
    insert_after_idx = -1
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('(tags ') or stripped.startswith('(descr '):
            insert_after_idx = i
    
    if insert_after_idx < 0:
        for i, line in enumerate(lines):
            if line.strip().startswith('(layer '):
                insert_after_idx = i
    
    if insert_after_idx >= 0:
        result_lines = lines[:insert_after_idx + 1] + insert_items + lines[insert_after_idx + 1:]
    else:
        result_lines = [lines[0]] + insert_items + lines[1:]
    
    return '\n'.join(result_lines)

def add_net_to_pad(fp_text, pad_number, net_number, net_name):
    """Add (net N "name") to a specific pad in a footprint using balanced paren matching."""
    # Find the pad definition by number
    pad_start = fp_text.find(f'(pad "{pad_number}" ')
    if pad_start < 0:
        pad_start = fp_text.find(f'(pad "{pad_number}"\n')
    if pad_start < 0:
        return fp_text
    
    # Find matching closing paren
    depth = 0
    i = pad_start
    while i < len(fp_text):
        if fp_text[i] == '(':
            depth += 1
        elif fp_text[i] == ')':
            depth -= 1
            if depth == 0:
                pad_end = i
                break
        i += 1
    else:
        return fp_text
    
    pad_content = fp_text[pad_start:pad_end]
    net_str = f'\n\t\t(net {net_number} "{net_name}")'
    closing_str = '\n\t)'
    new_pad = pad_content + net_str + closing_str
    return fp_text[:pad_start] + new_pad + fp_text[pad_end + 1:]

def add_property(fp_text, prop_name, prop_value, x, y):
    """Add a property to a footprint after the last existing property."""
    if f'(property "{prop_name}"' in fp_text:
        return fp_text  # Already exists
    
    # Find the last property
    last_prop = -1
    search_from = 0
    while True:
        idx = fp_text.find('(property "', search_from)
        if idx < 0:
            break
        last_prop = idx
        search_from = idx + 1
    
    if last_prop < 0:
        return fp_text
    
    # Find the end of this property (matching paren)
    depth = 0
    i = last_prop
    while i < len(fp_text):
        if fp_text[i] == '(':
            depth += 1
        elif fp_text[i] == ')':
            depth -= 1
            if depth == 0:
                prop_end = i + 1
                break
        i += 1
    else:
        return fp_text
    
    prop_str = (
f'\t(property "{prop_name}" "{prop_value}"\n'
f'\t\t(at {x} {y} 0)\n'
f'\t\t(unlocked yes)\n'
f'\t\t(layer "F.Fab")\n'
f'\t\t(hide yes)\n'
f'\t\t(uuid "{nu()}")\n'
f'\t\t(effects (font (size 1.27 1.27)))\n'
f'\t)'
)
    
    return fp_text[:prop_end] + '\n' + prop_str + fp_text[prop_end:]

r_fp_raw = read_fp(R1_FP_LIB, R1_FP_NAME)
d_fp_raw = read_fp(D1_FP_LIB, D1_FP_NAME)

r_fp = embed_fp(r_fp_raw, 'R1', R1_FP_FULL, 50, 50, '220')
d_fp = embed_fp(d_fp_raw, 'D1', D1_FP_FULL, 70, 50, 'LED')

# Add Footprint, Datasheet, Description properties if missing
r_fp = add_property(r_fp, 'Footprint', R1_FP_FULL, 50, 50)
r_fp = add_property(r_fp, 'Datasheet', '~', 50, 50)
r_fp = add_property(r_fp, 'Description', '', 50, 50)

d_fp = add_property(d_fp, 'Footprint', D1_FP_FULL, 70, 50)
d_fp = add_property(d_fp, 'Datasheet', '~', 70, 50)
d_fp = add_property(d_fp, 'Description', '', 70, 50)

# Add net assignments to pads
# R1 at (50,50): pad 1 (0,0) -> net 1 (Arduino_D13), pad 2 (10.16,0) -> net 3 (D1-A)
r_fp = add_net_to_pad(r_fp, '1', 1, '/Arduino_D13')
r_fp = add_net_to_pad(r_fp, '2', 3, 'Net-(D1-A)')

# D1 at (70,50): pad 1 (0,0) cathode -> net 2 (GND), pad 2 (2.54,0) anode -> net 3 (D1-A)
d_fp = add_net_to_pad(d_fp, '1', 2, 'GND')
d_fp = add_net_to_pad(d_fp, '2', 3, 'Net-(D1-A)')

# Board outline: rectangle around components with clearance
outline_w = 40
outline_h = 35
# Center the outline around (60, 50)
ox0 = round(60 - outline_w / 2, 2)
oy0 = round(50 - outline_h / 2, 2)
ox1 = round(60 + outline_w / 2, 2)
oy1 = round(50 + outline_h / 2, 2)

outline = (
f'\t(gr_line (start {ox0} {oy0}) (end {ox1} {oy0}) (stroke (width 0.15) (type default)) (layer "Edge.Cuts") (uuid "{nu()}"))\n'
f'\t(gr_line (start {ox1} {oy0}) (end {ox1} {oy1}) (stroke (width 0.15) (type default)) (layer "Edge.Cuts") (uuid "{nu()}"))\n'
f'\t(gr_line (start {ox1} {oy1}) (end {ox0} {oy1}) (stroke (width 0.15) (type default)) (layer "Edge.Cuts") (uuid "{nu()}"))\n'
f'\t(gr_line (start {ox0} {oy1}) (end {ox0} {oy0}) (stroke (width 0.15) (type default)) (layer "Edge.Cuts") (uuid "{nu()}"))\n'
)

# Routing: avoid shorting D1 pads
# R1 pad 1 (50, 50) -> go down to (50, 65) on net 1
# R1 pad 2 (60.16, 50) -> go up to (60.16, 43), right to (72.54, 43), down to D1 pad 2 (72.54, 50) on net 3
# D1 pad 1 (70, 50) -> go down to (70, 65) on net 2

tracks = (
f'\t(segment (start 60.16 50) (end 60.16 43) (width 0.25) (layer "F.Cu") (net 3) (uuid "{nu()}"))\n'
f'\t(segment (start 60.16 43) (end 72.54 43) (width 0.25) (layer "F.Cu") (net 3) (uuid "{nu()}"))\n'
f'\t(segment (start 72.54 43) (end 72.54 50) (width 0.25) (layer "F.Cu") (net 3) (uuid "{nu()}"))\n'
f'\t(segment (start 50 50) (end 50 60) (width 0.25) (layer "F.Cu") (net 1) (uuid "{nu()}"))\n'
f'\t(segment (start 70 50) (end 70 60) (width 0.25) (layer "F.Cu") (net 2) (uuid "{nu()}"))\n'
)

pcb = f'''(kicad_pcb
\t(version 20240108)
\t(generator "pcbnew")
\t(generator_version "8.0")
\t(general
\t\t(thickness 1.6)
\t\t(legacy_teardrops no)
\t)
\t(paper "A4")
\t(title_block
\t\t(title "LED Blink Circuit")
\t\t(date "2026-06-07")
\t\t(rev "1.0")
\t)
\t(layers
\t\t(0 "F.Cu" signal)
\t\t(31 "B.Cu" signal)
\t\t(32 "B.Adhes" user "B.Adhesive")
\t\t(33 "F.Adhes" user "F.Adhesive")
\t\t(34 "B.Paste" user)
\t\t(35 "F.Paste" user)
\t\t(36 "B.SilkS" user "B.Silkscreen")
\t\t(37 "F.SilkS" user "F.Silkscreen")
\t\t(38 "B.Mask" user)
\t\t(39 "F.Mask" user)
\t\t(40 "Dwgs.User" user "User.Drawings")
\t\t(41 "Cmts.User" user "User.Comments")
\t\t(42 "Eco1.User" user "User.Eco1")
\t\t(43 "Eco2.User" user "User.Eco2")
\t\t(44 "Edge.Cuts" user)
\t\t(45 "Margin" user)
\t\t(46 "B.CrtYd" user "B.Courtyard")
\t\t(47 "F.CrtYd" user "F.Courtyard")
\t\t(48 "B.Fab" user)
\t\t(49 "F.Fab" user)
\t)
\t(setup
\t\t(stackup
\t\t\t(layer "F.SilkS" (type "Top Silk Screen"))
\t\t\t(layer "F.Paste" (type "Top Solder Paste"))
\t\t\t(layer "F.Mask" (type "Top Solder Mask") (color "Green") (thickness 0.01))
\t\t\t(layer "F.Cu" (type "copper") (thickness 0.035))
\t\t\t(layer "dielectric 1" (type "core") (thickness 1.51) (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
\t\t\t(layer "B.Cu" (type "copper") (thickness 0.035))
\t\t\t(layer "B.Mask" (type "Bottom Solder Mask") (color "Green") (thickness 0.01))
\t\t\t(layer "B.Paste" (type "Bottom Solder Paste"))
\t\t\t(layer "B.SilkS" (type "Bottom Silk Screen"))
\t\t\t(copper_finish "None")
\t\t\t(dielectric_constraints no)
\t\t)
\t\t(pad_to_mask_clearance 0)
\t\t(allow_soldermask_bridges_in_footprints no)
\t\t(aux_axis_origin 0 0)
\t\t(grid_origin 0 0)
\t\t(pcbplotparams
\t\t\t(layerselection 0x0000030_80000001)
\t\t\t(plot_on_all_layers_selection 0x0000000_00000000)
\t\t\t(disableapertmacros no)
\t\t\t(usegerberextensions no)
\t\t\t(usegerberattributes yes)
\t\t\t(usegerberadvancedattributes yes)
\t\t\t(creategerberjobfile yes)
\t\t\t(dashed_line_dash_ratio 12.000000)
\t\t\t(dashed_line_gap_ratio 3.000000)
\t\t\t(svgprecision 6)
\t\t\t(plotframeref no)
\t\t\t(viasonmask no)
\t\t\t(mode 1)
\t\t\t(useauxorigin no)
\t\t\t(hpglpennumber 1)
\t\t\t(hpglpenspeed 20)
\t\t\t(hpglpendiameter 15.000000)
\t\t\t(pdf_front_fp_property_popups yes)
\t\t\t(pdf_back_fp_property_popups yes)
\t\t\t(dxfpolygonmode yes)
\t\t\t(dxfimperialunits yes)
\t\t\t(dxfusepcbnewfont yes)
\t\t\t(psnegative no)
\t\t\t(psa4output no)
\t\t\t(plotreference yes)
\t\t\t(plotvalue yes)
\t\t\t(plotfptext yes)
\t\t\t(plotinvisibletext no)
\t\t\t(sketchpadsonfab no)
\t\t\t(subtractmaskfromsilk no)
\t\t\t(outputformat 1)
\t\t\t(mirror no)
\t\t\t(drillshape 1)
\t\t\t(scaleselection 1)
\t\t\t(outputdirectory "")
\t\t)
\t)
\t(net 0 "")
\t(net 1 "/Arduino_D13")
\t(net 2 "GND")
\t(net 3 "Net-(D1-A)")
{r_fp}
{d_fp}
{tracks}
{outline}
)\n'''

with open(PCB_FILE, 'wb') as f:
    f.write(pcb.encode('utf-8'))
print('PCB written')

# =========== 4. ERC ===========
r = subprocess.run([r'C:\Program Files\KiCad\8.0\bin\kicad-cli.exe', 'sch', 'erc', '-o', f'{PROJ_DIR}/my-board.rpt', SCH_FILE], capture_output=True, text=True)
with open(f'{PROJ_DIR}/my-board.rpt') as f:
    rpt = f.read()
errors = len(re.findall(r'; error', rpt))
warnings = len(re.findall(r'; warning', rpt))
print(f'ERC: {errors} errors, {warnings} warnings')

# =========== 5. BOM ===========
NET_FILE = f'{PROJ_DIR}/my-board.net'
subprocess.run([r'C:\Program Files\KiCad\8.0\bin\kicad-cli.exe', 'sch', 'export', 'netlist', '-o', NET_FILE, SCH_FILE], capture_output=True, text=True)

with open(NET_FILE) as f:
    net_lines = f.read()

comps = []
for m in re.finditer(r'\(comp \(ref "([^"]+)"\)\s*\(value "([^"]*)"\)[\s\S]*?\)\s*\)', net_lines):
    ref = m.group(1)
    val = m.group(2)
    block = m.group(0)
    fp_m = re.search(r'\(field \(name "Footprint"\) "([^"]*)"', block)
    fp = fp_m.group(1) if fp_m else ''
    desc_m = re.search(r'\(description "([^"]*)"', block)
    desc = desc_m.group(1) if desc_m else ''
    comps.append({'ref': ref, 'value': val, 'footprint': fp, 'description': desc})

bom_csv = 'Ref,Value,Footprint,Description\n'
for c in comps:
    bom_csv += f'{c["ref"]},{c["value"]},{c["footprint"]},{c["description"]}\n'
with open(f'{PROJ_DIR}/my-board-bom.csv', 'w') as f:
    f.write(bom_csv)

bom_txt = '=== Bill of Materials ===\n\n'
bom_txt += f'{"Ref":<8} {"Value":<16} {"Footprint":<60} {"Description"}\n'
bom_txt += '-'*130 + '\n'
for c in comps:
    bom_txt += f'{c["ref"]:<8} {c["value"]:<16} {c["footprint"]:<60} {c["description"]}\n'

with open(f'{PROJ_DIR}/my-board-bom.txt', 'w') as f:
    f.write(bom_txt)
print(bom_txt)
print(f'\nFiles:')
for fname in [SCH_FILE, PCB_FILE, PROJ_FILE, f'{PROJ_DIR}/my-board-bom.csv', f'{PROJ_DIR}/my-board-bom.txt']:
    print(f'  {fname}')
