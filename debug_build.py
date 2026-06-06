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

# Find sections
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

print(f'lib_symbols: {ls_start} to {ls_end}')
print(f'First 50 bytes after lib_symbols: {repr(tpl[ls_end:ls_end+50])}')

# Find UUID
uuid_idx = tpl.index('"0d35483a-0b12-46cc-b9f2-896fd6831779"')
print(f'UUID at: {uuid_idx}')

# Find sheet_instances
si_start = tpl.index('(sheet_instances')
print(f'sheet_instances at: {si_start}')

# Find last symbol instance
last_close_before_si = tpl.rindex(')', 0, si_start)
print(f'Last close before SI: {last_close_before_si}')

# Find first symbol after lib_symbols
first_sym_after_ls = tpl.index('(symbol', ls_end)
print(f'First symbol after LS: {first_sym_after_ls}')

# Show context around those positions
print(f'Context around {ls_end}:')
print(repr(tpl[ls_end-20:ls_end+80]))

print(f'Context around {last_close_before_si}:')
print(repr(tpl[last_close_before_si-20:last_close_before_si+20]))

# Simplified test
new_lib = f'(lib_symbols\r\n{gnd_lib}\r\n)\r\n'

# Everything from lib_symbols end to last close before SI becomes our playground
middle = tpl[first_sym_after_ls:last_close_before_si+1]
print(f'Middle length: {len(middle)}')
print(f'Middle first 100: {repr(middle[:100])}')
print(f'Middle last 100: {repr(middle[-100:])}')

# Now let's just replace the middle
result = tpl[:first_sym_after_ls] + '(REPLACED)\r\n' + tpl[last_close_before_si+1:]

# Check depth
depth = 0
for i, c in enumerate(result):
    if c == '(': depth += 1
    elif c == ')':
        depth -= 1
        if depth < 0:
            print(f'Extra ) at pos {i}')
            print(f'Context: {repr(result[i-30:i+30])}')
            break
if depth == 0:
    print(f'Simple replacement OK, depth=0')
else:
    print(f'Simple replacement depth={depth}')
