# example6.py: a sun in shades of grey, darkening from its centre to its edge.
import cmath
import math
from penrose import PenroseP3, BtileS

z = [cmath.exp(1j * k * math.pi / 5) for k in range(6)]
tiles = [BtileS(z[k], 0, z[k + 1]) if k % 2 == 0 else BtileS(z[k + 1], 0, z[k])
         for k in range(5)]

def grey(e):
    """White at the centre of the sun, shading to black at its edge."""
    v = 15 - min(int(15 * abs(e.centre())), 15)
    return f'#{v:x}{v:x}{v:x}'

config = {'tile-opacity': 1, 'base-stroke-width': 0,
          'Ltile-colour': grey, 'Stile-colour': grey}
tiling = PenroseP3(ngen=4, config=config)
tiling.set_initial_tiles(tiles)
tiling.make_tiling()
tiling.write_svg('example6.svg')
