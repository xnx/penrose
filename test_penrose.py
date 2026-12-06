"""Tests of penrose.py, for pytest or run directly:

    python test_penrose.py
"""

import cmath
import math
import re
import xml.etree.ElementTree as ET
from collections import Counter

from penrose import BtileL, BtileS, PenroseP3, phi, psi


def single_tile():
    return BtileL(-phi / 2, 1j * math.sin(math.pi / 5), phi / 2)


def sun():
    z = [cmath.exp(1j * k * math.pi / 5) for k in range(6)]
    return [BtileS(z[k], 0, z[k + 1]) if k % 2 == 0
            else BtileS(z[k + 1], 0, z[k]) for k in range(5)]


def made(tiles, ngen, **config):
    tiling = PenroseP3(ngen=ngen, config=config)
    tiling.set_initial_tiles(tiles)
    tiling.make_tiling()
    return tiling


def test_deflation():
    """Each triangle deflates into triangles psi times smaller that cover it,
    their vertices in the order of the figures of the blog post."""
    for e in (single_tile(), sun()[0]):
        children = e.deflate()
        assert all(abs(c.side() - psi * e.side()) < 1e-12 for c in children)
        area = sum(abs(((c.B - c.A).conjugate() * (c.C - c.A)).imag)
                   for c in children)
        assert abs(area - abs(((e.B - e.A).conjugate()
                               * (e.C - e.A)).imag)) < 1e-12


def test_fibonacci():
    """From one B_L triangle, the numbers of triangles are alternate
    Fibonacci numbers, F_{2n+1} and F_{2n}."""
    fib = [0, 1]
    while len(fib) < 20:
        fib.append(fib[-1] + fib[-2])
    tiling = PenroseP3()
    tiling.set_initial_tiles([single_tile()])
    for n in range(1, 8):
        tiling.deflate()
        counts = Counter(type(e).__name__ for e in tiling.elements)
        assert (counts['BtileL'], counts['BtileS']) == (fib[2 * n + 1],
                                                        fib[2 * n])


def test_matching():
    """Deflated tilings obey the matching rules, and mismatches finds a rhomb
    turned the wrong way round."""
    for tiles in ([single_tile()], sun()):
        for ngen in range(6):
            assert not made(tiles, ngen).mismatches()
    tiling = made(sun(), 4)
    e = min(tiling.elements, key=lambda e: abs(e.centre()))
    e.A, e.C = e.C, e.A
    assert len(tiling.mismatches()) == 4


def test_periodic():
    """A periodic tiling by thick rhombs obeys arcs at the midpoints of the
    edges, but not arcs that cross them off-centre."""
    e1, e2 = 1, cmath.exp(2j * math.pi / 5)
    cells = []
    for i in range(-4, 5):
        for j in range(-4, 5):
            O = i * e1 + j * e2
            cells.append(BtileL(O, O + e1, O + e1 + e2) if (i + j) % 2 == 0
                         else BtileL(O + e1 + e2, O + e2, O))
    assert not made(cells, 0, **{'arc-radius': 0.5,
                                 'reflect-x': False}).mismatches()
    assert len(made(cells, 0, **{'reflect-x': False}).mismatches()) == 144


def test_remove_dupes():
    """Inside the patch, the two halves of each rhomb become one."""
    tiling = made([single_tile()], 5, **{'reflect-x': False})
    triangles = made([single_tile()], 5, **{'reflect-x': False,
                                             'draw-rhombuses': False})
    centres = Counter(triangles._key(e.centre()) for e in triangles.elements)
    assert len(tiling.elements) == len(centres)
    assert set(centres.values()) == {1, 2}


def test_svg():
    """The image is well-formed XML, with valid colours."""
    tiling = made(sun(), 4, **{'random-tile-colours': True,
                               'draw-arcs': True})
    svg = tiling.make_svg()
    root = ET.fromstring(svg.split('\n', 1)[1])
    paths = root.findall('.//{http://www.w3.org/2000/svg}path')
    assert len(paths) == 3 * len(tiling.elements)
    fills = re.findall(r'fill="(#[^"]*)"', svg)
    assert fills and all(re.fullmatch('#[0-9a-f]{3}', f) for f in fills)


def test_transforms():
    """Rotation and flips move the tiling without breaking it."""
    tiling = made(sun(), 3, rotate=0.3, **{'flip-y': True, 'flip-x': True})
    assert not tiling.mismatches()


if __name__ == '__main__':
    tests = [f for name, f in sorted(globals().items())
             if name.startswith('test_')]
    for test in tests:
        test()
        print('ok', test.__name__)
