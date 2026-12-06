# example4.py: a sun whose colours change with distance from its centre.
import cmath
import math
from penrose import PenroseP3, BtileS

z = [cmath.exp(1j * k * math.pi / 5) for k in range(6)]
tiles = [BtileS(z[k], 0, z[k + 1]) if k % 2 == 0 else BtileS(z[k + 1], 0, z[k])
         for k in range(5)]

def level(e):
    """0 at the centre of the sun, rising to 15 at its edge."""
    return min(int(16 * abs(e.centre())), 15)

def Ltile_colour(e):
    return f'#f{level(e):x}0'           # from red to yellow

def Stile_colour(e):
    return f'#f{15 - level(e):x}0'      # from yellow to red

config = {'tile-opacity': 0.9, 'stroke-colour': '#000',
          'Ltile-colour': Ltile_colour, 'Stile-colour': Stile_colour}
tiling = PenroseP3(ngen=6, config=config)
tiling.set_initial_tiles(tiles)
tiling.make_tiling()
tiling.write_svg('example4.svg')
