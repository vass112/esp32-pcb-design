"""Use KiCad's Python scripting to check the R symbol's pin positions"""
import sys
sys.path.insert(0, r'C:\Program Files\KiCad\8.0\bin\python')
sys.path.insert(0, r'C:\Program Files\KiCad\8.0\bin\Lib\site-packages')

# Try to load the symbol lib
try:
    import kicad_sym
except:
    pass

# Use the sexpr parser directly
from sexpr.sexpr import parse as sexpr_parse

with open(r'C:\Program Files\KiCad\8.0\share\kicad\symbols\Device.kicad_sym') as f:
    data = f.read()

# Parse the entire file as sexpr
try:
    parsed = sexpr_parse(data)
except Exception as e:
    print(f'Parse error: {e}')
    # Try manual search
    pass

# Find kicad_symbol_lib
for item in parsed:
    if item and isinstance(item, list) and item[0] == 'kicad_symbol_lib':
        for sym in item[1:]:
            if isinstance(sym, list) and sym[0] == 'symbol':
                name = sym[1] if len(sym) > 1 else ''
                if name == 'R':
                    print(f'Found symbol R')
                    # Find pins
                    for child in sym:
                        if isinstance(child, list) and child[0] == 'pin':
                            # Find number and at
                            num = None
                            at = None
                            for c in child:
                                if isinstance(c, list) and c[0] == 'number':
                                    num = c[1]
                                if isinstance(c, list) and c[0] == 'at':
                                    at = (c[1], c[2], c[3])
                            print(f'  Pin {num}: at {at}')
                    break
        break
