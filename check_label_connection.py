with open('C:/Program Files/KiCad/8.0/share/kicad/template/Arduino_Nano/Arduino_Nano.kicad_sch', 'rb') as f:
    tpl = f.read().decode('utf-8')

# Find label "D4" at (71.12, 46.99) and show everything around it
idx = tpl.index('"D4"')
# Show 500 chars before and after
start = max(0, idx - 500)
end = min(len(tpl), idx + 300)
print(tpl[start:end])
