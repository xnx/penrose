# example8.py: a sun with tiles in random colours, and its arcs.
import cmath
import math
from penrose import PenroseP3, BtileS

z = [cmath.exp(1j * k * math.pi / 5) for k in range(6)]
tiles = [BtileS(z[k], 0, z[k + 1]) if k % 2 == 0 else BtileS(z[k + 1], 0, z[k])
         for k in range(5)]

config = {'random-tile-colours': True, 'draw-arcs': True,
          'Aarc-colour': '#f44', 'Carc-colour': '#44f'}
tiling = PenroseP3(ngen=4, config=config)
tiling.set_initial_tiles(tiles)
tiling.make_tiling()
tiling.write_svg('example8.svg')
