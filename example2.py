# example2.py: a "sun", from five B_S triangles around their apex.
import cmath
import math
from penrose import PenroseP3, BtileS

# The triangles' apexes are at the origin, and their bases join the points
# z_k = exp(i k pi/5) on the unit circle, k = 0, 1, ..., 5. Each triangle is
# the mirror image of the next, so A and C alternate between the z_k.
z = [cmath.exp(1j * k * math.pi / 5) for k in range(6)]
tiles = [BtileS(z[k], 0, z[k + 1]) if k % 2 == 0 else BtileS(z[k + 1], 0, z[k])
         for k in range(5)]

config = {'tile-opacity': 0.9, 'stroke-colour': '#800',
          'Stile-colour': '#f00', 'Ltile-colour': '#ff0'}
tiling = PenroseP3(ngen=4, config=config)
tiling.set_initial_tiles(tiles)
tiling.make_tiling()
tiling.write_svg('example2.svg')
