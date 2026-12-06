# example7.py: two B_L triangles, deflated six times, in a wide image.
import cmath
import math
from penrose import PenroseP3, BtileL, phi

# The first triangle has unit sides and its base centred on the origin; the
# second shares its side BC, and its vertex A is the first's turned through
# 72 degrees clockwise about C.
A1, B, C = -phi / 2, 1j * math.sin(math.pi / 5), phi / 2
A2 = C + (A1 - C) * cmath.exp(-2j * math.pi / 5)

config = {'tile-opacity': 1, 'stroke-colour': 'none',
          'Ltile-colour': '#006600', 'Stile-colour': '#66ff66',
          'width': 1200, 'height': 900, 'rotate': math.pi / 2}
tiling = PenroseP3(ngen=6, config=config)
tiling.set_initial_tiles([BtileL(A1, B, C), BtileL(A2, B, C)])
tiling.make_tiling()
tiling.write_svg('example7.svg')
