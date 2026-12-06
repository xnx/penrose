# example1.py: the deflation of a single B_L triangle.
import math
from penrose import PenroseP3, BtileL, phi

# A B_L triangle with sides of unit length, its base on the x-axis and
# centred on the origin.
A, C = -phi / 2, phi / 2
B = 1j * math.sin(math.pi / 5)

tiling = PenroseP3(ngen=5)
tiling.set_initial_tiles([BtileL(A, B, C)])
tiling.make_tiling()
tiling.write_svg('example1.svg')
