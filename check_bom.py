import codecs

files = [
    'C:/Users/DELL/my-board/my-board.kicad_sch',
    'C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch'
]

for path in files:
    with open(path, 'rb') as f:
        data = f.read()
    # Check first 4 bytes for BOM
    if data[:3] == b'\xef\xbb\xbf':
        bom = 'UTF-8 BOM'
    elif data[:2] == b'\xff\xfe':
        bom = 'UTF-16 LE BOM'
    elif data[:2] == b'\xfe\xff':
        bom = 'UTF-16 BE BOM'
    else:
        bom = 'No BOM'
    print(f'{path.split("/")[-1]}: {bom}, first 50 bytes: {data[:50]}')
    print(f'  Starts with (kicad_sch: {data[:10] == b"(kicad_sch"}')
    print()
