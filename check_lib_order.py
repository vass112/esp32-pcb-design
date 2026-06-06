with open('C:/Users/DELL/my-board/my-board.kicad_sch', 'rb') as f:
    c = f.read().decode('utf-8')

# Find Device:R lib symbol
idx = c.index('(symbol "Device:R"')

import re

# Print the ENTIRE pins section between (pin_numbers hide) and the first property
# Actually, print a section around the pin definitions
print("Section after pin_names and before property:")
depth = 0
i = idx
# Find (exclude_from_sim
sim_idx = c.index('(exclude_from_sim', idx)
# Find after this
print(repr(c[sim_idx-50:sim_idx+300]))
