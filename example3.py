# example3.py: a five-pointed star, from five B_L triangles, with its arcs.
import cmath
import math
from penrose import PenroseP3, BtileL, phi

# The triangles share the vertex A at the origin. Their apexes, B, lie at unit
# distance in the directions that are multiples of 72 degrees, and their
# vertices C at distance phi in the directions halfway between.
def polar(r, degrees):
    return cmath.rect(r, math.radians(degrees))

tiles = []
for k in range(5):
    if k % 2 == 0:
        B, C = polar(1, 36 * k), polar(phi, 36 * (k + 1))
    else:
        B, C = polar(1, 36 * (k + 1)), polar(phi, 36 * k)
    tiles.append(BtileL(0, B, C))

config = {'draw-arcs': True, 'arc-stroke-width': 0.08,
          'Aarc-colour': '#ff5e25', 'Carc-colour': '#255eff',
          'Stile-colour': '#090', 'Ltile-colour': '#9f3',
          'rotate': -math.pi / 2}
tiling = PenroseP3(ngen=4, config=config)
tiling.set_initial_tiles(tiles)
tiling.make_tiling()
tiling.write_svg('example3.svg')
