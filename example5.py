# example5.py: the arcs of a star alone, without its tiles.
import cmath
import math
from penrose import PenroseP3, BtileL, phi

def polar(r, degrees):
    return cmath.rect(r, math.radians(degrees))

tiles = []
for k in range(5):
    if k % 2 == 0:
        B, C = polar(1, 36 * k), polar(phi, 36 * (k + 1))
    else:
        B, C = polar(1, 36 * (k + 1)), polar(phi, 36 * k)
    tiles.append(BtileL(0, B, C))

config = {'draw-tiles': False, 'draw-arcs': True, 'arc-stroke-width': 0.15,
          'Aarc-colour': '#ff5e25', 'Carc-colour': '#255eff',
          'rotate': -math.pi / 2}
tiling = PenroseP3(ngen=5, config=config)
tiling.set_initial_tiles(tiles)
tiling.make_tiling()
tiling.write_svg('example5.svg')
