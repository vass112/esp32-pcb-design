with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Find a label that's NOT a power label
# Skip power labels (GND, VCC, +5V)
idx = 0
count = 0
while True:
    idx = tpl.find('\n\t(label "', idx)
    if idx < 0:
        break
    # Check if it's a power label
    end_quote = tpl.find('"', idx + 10)
    label_name = tpl[idx+10:end_quote]
    count += 1
    # Show the label and next 200 chars after it to see what's around
    start_show = max(0, idx - 200)
    end_show = min(len(tpl), idx + 300)
    print(f'=== Label {count}: "{label_name}" at offset {idx} ===')
    print(repr(tpl[start_show:end_show]))
    print()
    if count >= 3:
        break
    idx += 1
