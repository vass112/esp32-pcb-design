"""Check pin connections using KiCad's Python API"""
import pcbnew  # This will fail in standalone Python

import sys
sys.path.insert(0, r'C:\Program Files\KiCad\8.0\bin\Lib\site-packages')

# Use kicad_netlist_reader or similar
try:
    import kicad_netlist_reader
except ImportError:
    pass

# Actually, let's just use the schematic loader
import sexpr  # s-expression parser if available
