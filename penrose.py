"""Penrose's P3 tiling, by thick and thin rhombs, drawn as an SVG image.

The tiling is made by deflation: each of a set of Robinson triangles is divided
into smaller Robinson triangles, repeatedly, and each triangle is then drawn,
with its mirror image in its base, as a rhomb.
"""

import math
import random
from collections import defaultdict

# The golden ratio, phi, and its inverse, psi = phi - 1, for which
# psi**2 = 1 - psi.
phi = (1 + math.sqrt(5)) / 2
psi = phi - 1
psi2 = 1 - psi


def xy(z):
    """The point z = x + iy as the SVG coordinates "x,y"."""
    return f'{z.real:.6g},{z.imag:.6g}'


def arc_path(U, V, W, r):
    """The SVG path of the circular arc of radius r about U, from the side UV
    to the side UW."""
    start = U + r * (V - U) / abs(V - U)
    end = U + r * (W - U) / abs(W - U)
    # The angle at U is less than 180 degrees, so the arc is the shorter one
    # (large-arc flag 0), drawn anticlockwise (sweep flag 1) if end lies
    # anticlockwise of start, as seen from U.
    sweep = int(((start - U).conjugate() * (end - U)).imag > 0)
    return f'M{xy(start)} A{r:.6g},{r:.6g} 0 0 {sweep} {xy(end)}'


class RobinsonTriangle:
    """A Robinson triangle, and the rhomb formed from it and its mirror image
    in its base.

    The vertices are complex numbers, x + iy: A and C are at the ends of the
    base, and B is the apex. Each rhomb is decorated with two arcs, centred on
    A and C, whose radii are given by arc_radii.
    """

    def __init__(self, A, B, C):
        self.A, self.B, self.C = A, B, C

    def centre(self):
        """The centre of the rhomb: the midpoint of the triangle's base."""
        return (self.A + self.C) / 2

    def mirror_apex(self):
        """The rhomb's fourth vertex: the apex's mirror image in the base."""
        return self.A + self.C - self.B

    def side(self):
        """The length of the rhomb's sides (the triangle's equal sides)."""
        return abs(self.B - self.A)

    def vertices(self, rhombus=True):
        """The vertices of the rhomb, or of the triangle if rhombus is False."""
        return [self.A, self.B, self.C] + ([self.mirror_apex()] if rhombus
                                           else [])

    def path(self, rhombus=True):
        """The SVG path of the rhomb, or of the triangle if rhombus is False."""
        return 'M' + ' L'.join(xy(z) for z in self.vertices(rhombus)) + 'Z'

    def arcs(self, rho, rhombus=True):
        """The SVG paths of the arcs about A and C, for the arc radius rho
        (see arc_radii). If rhombus is False, each arc stops at the base."""
        rA, rC = (r * self.side() for r in self.arc_radii(rho))
        DA, DC = ((self.mirror_apex(),) * 2 if rhombus else (self.C, self.A))
        return (arc_path(self.A, self.B, DA, rA),
                arc_path(self.C, self.B, DC, rC))

    def conjugate(self):
        """The triangle's reflection in the x-axis. The vertices are complex
        numbers, so it is made of their complex conjugates."""
        return type(self)(self.A.conjugate(), self.B.conjugate(),
                          self.C.conjugate())

    def transform(self, f):
        """Move the triangle's vertices by the function f."""
        self.A, self.B, self.C = f(self.A), f(self.B), f(self.C)


class BtileL(RobinsonTriangle):
    """The larger P3 Robinson triangle, B_L, half of a thick rhomb: an obtuse
    triangle with sides in the ratio 1 : 1 : phi."""

    def arc_radii(self, rho):
        """The radii of the arcs about A and C, as fractions of the side."""
        return 1 - rho, rho

    def deflate(self):
        """Divide the triangle into two smaller B_L triangles and a B_S
        triangle, and return them in a list."""
        # D divides AB, and E divides AC, in the golden ratio, the longer part
        # next to A. The order of each triangle's vertices fixes which way
        # round it is (see arc_radii).
        D = psi2 * self.A + psi * self.B
        E = psi2 * self.A + psi * self.C
        return [BtileL(E, D, self.A),
                BtileS(D, E, self.B),
                BtileL(self.C, E, self.B)]


class BtileS(RobinsonTriangle):
    """The smaller P3 Robinson triangle, B_S, half of a thin rhomb: an acute
    triangle with sides in the ratio 1 : 1 : psi."""

    def arc_radii(self, rho):
        """The radii of the arcs about A and C, as fractions of the side."""
        return rho, rho

    def deflate(self):
        """Divide the triangle into a smaller B_S triangle and a B_L triangle,
        and return them in a list."""
        # D divides BA in the golden ratio, the longer part next to B.
        D = psi * self.A + psi2 * self.B
        return [BtileS(D, self.C, self.A),
                BtileL(self.C, D, self.B)]


class PenroseP3:
    """A P3 Penrose tiling, made by deflating a set of Robinson triangles."""

    def __init__(self, ngen=4, config=None):
        """Make a tiling to be deflated for ngen generations. The appearance
        of its SVG image is set by the key, value pairs of config, which
        replace those of the default configuration below. Lengths are given
        as fractions of the side of a tile."""

        self.ngen = ngen
        self.config = {
            'width': '100%', 'height': '100%',  # the SVG image's size
            'margin': 0.02,                     # of the tiling's width
            'draw-tiles': True,
            'draw-rhombuses': True,             # or Robinson triangles
            'stroke-colour': '#fff',            # of the tiles' edges
            'base-stroke-width': 0.05,
            'tile-opacity': 0.6,
            'Ltile-colour': '#0035f3',          # a colour, or a function
            'Stile-colour': '#08f',             # of the triangle
            'random-tile-colours': False,
            'draw-arcs': False,
            'arc-radius': 0.25,                 # anything but 0.5
            'arc-stroke-width': 0.05,
            'Aarc-colour': '#f00',
            'Carc-colour': '#00f',
            'reflect-x': True,                  # add the mirror image in y = 0
            'rotate': 0,                        # anticlockwise, in radians
            'flip-y': False,                    # reflect in the y-axis
            'flip-x': False,                    # reflect in the x-axis
        }
        self.config.update(config or {})
        self.elements = []

    def set_initial_tiles(self, tiles):
        """Start from the Robinson triangles tiles."""
        self.elements = list(tiles)

    def deflate(self):
        """Deflate each triangle in the tiling by one generation."""
        self.elements = [child for element in self.elements
                         for child in element.deflate()]

    def side(self):
        """The length of the sides of the tiles."""
        return self.elements[0].side()

    def _key(self, z):
        """A key that is the same for two points that differ only by rounding
        error. Distinct vertices and rhomb centres in a tiling are more than
        half a side apart, so rounding to a thousandth of a side cannot merge
        two of them, and splits one only with negligible probability."""
        tol = self.side() / 1000
        return round(z.real / tol), round(z.imag / tol)

    def remove_dupes(self):
        """Keep only one of each pair of triangles that form the same rhomb:
        the two share their base, and so the rhomb's centre."""
        unique = {}
        for element in self.elements:
            unique.setdefault(self._key(element.centre()), element)
        self.elements = list(unique.values())

    def add_conjugate_elements(self):
        """Extend the tiling by its reflection in the x-axis."""
        self.elements.extend([e.conjugate() for e in self.elements])

    def rotate(self, theta):
        """Rotate the tiling anticlockwise by theta radians."""
        rot = complex(math.cos(theta), math.sin(theta))
        for e in self.elements:
            e.transform(lambda z: z * rot)

    def flip_y(self):
        """Reflect the tiling in the y-axis."""
        for e in self.elements:
            e.transform(lambda z: -z.conjugate())

    def flip_x(self):
        """Reflect the tiling in the x-axis."""
        for e in self.elements:
            e.transform(lambda z: z.conjugate())

    def make_tiling(self):
        """Make the tiling by deflating the initial triangles ngen times,
        then reflect, rotate and flip it as the configuration sets."""

        for _ in range(self.ngen):
            self.deflate()
        if self.config['reflect-x']:
            self.add_conjugate_elements()
        if self.config['draw-rhombuses']:
            self.remove_dupes()
        if self.config['rotate']:
            self.rotate(self.config['rotate'])
        # Each flip follows the rotation, and flip-x follows flip-y.
        if self.config['flip-y']:
            self.flip_y()
        if self.config['flip-x']:
            self.flip_x()

    def mismatches(self):
        """The edges of rhombs across which the arcs do not match.

        Each edge of a rhomb is crossed by one arc. The arcs of the two rhombs
        that share an edge must have the same colour (both about A or both
        about C) and cross it at the same point; three rhombs sharing an edge
        overlap. Return the edges that break these rules, each as a pair of
        vertices: the list is empty if the tiling obeys them.
        """

        rho = self.config['arc-radius']
        rhombs = {self._key(e.centre()): e for e in self.elements}.values()
        edges, crossings = {}, defaultdict(list)
        for e in rhombs:
            rA, rC = e.arc_radii(rho)
            D = e.mirror_apex()
            for U, V, r, arc in ((e.A, e.B, rA, 'A'), (e.A, D, rA, 'A'),
                                 (e.C, e.B, rC, 'C'), (e.C, D, rC, 'C')):
                edge = frozenset((self._key(U), self._key(V)))
                edges[edge] = U, V
                crossings[edge].append((arc, self._key(U + r * (V - U))))
        return [edges[edge] for edge, marks in crossings.items()
                if len(marks) > 2 or len(set(marks)) > 1]

    def get_tile_colour(self, e):
        """The colour of the tile e, as an SVG colour."""

        if self.config['random-tile-colours']:
            return f'#{random.randrange(0x1000):03x}'
        colour = self.config['Ltile-colour' if isinstance(e, BtileL)
                             else 'Stile-colour']
        return colour(e) if callable(colour) else colour

    def make_svg(self):
        """Make and return the SVG image of the tiling as a str."""

        config = self.config
        rhombus = config['draw-rhombuses']
        side = self.side()

        # The viewBox encloses the tiles, with a margin around them.
        points = [z for e in self.elements for z in e.vertices(rhombus)]
        xmin, xmax = min(z.real for z in points), max(z.real for z in points)
        ymin, ymax = min(z.imag for z in points), max(z.imag for z in points)
        margin = config['margin'] * max(xmax - xmin, ymax - ymin)
        xmin, ymin, xmax, ymax = (xmin - margin, ymin - margin,
                                  xmax + margin, ymax + margin)

        # SVG's y-axis points down the page, so the tiles are drawn in a group
        # that is reflected in the x-axis, so that y points up the page.
        svg = ['<?xml version="1.0" encoding="utf-8"?>',
               f'<svg xmlns="http://www.w3.org/2000/svg" version="1.1"'
               f' width="{config["width"]}" height="{config["height"]}"'
               f' viewBox="{xmin:.6g} {-ymax:.6g} {xmax - xmin:.6g}'
               f' {ymax - ymin:.6g}" preserveAspectRatio="xMidYMid meet">',
               '<g transform="scale(1,-1)" stroke-linejoin="round">']
        if config['draw-tiles']:
            svg.append(f'<g stroke="{config["stroke-colour"]}" stroke-width='
                       f'"{config["base-stroke-width"] * side:.6g}"'
                       f' fill-opacity="{config["tile-opacity"]}">')
            for e in self.elements:
                svg.append(f'<path fill="{self.get_tile_colour(e)}"'
                           f' d="{e.path(rhombus)}"/>')
            svg.append('</g>')
        # The arcs are drawn after all the tiles, so that no tile covers them.
        if config['draw-arcs']:
            svg.append(f'<g fill="none" stroke-width='
                       f'"{config["arc-stroke-width"] * side:.6g}">')
            for e in self.elements:
                arcA, arcC = e.arcs(config['arc-radius'], rhombus)
                svg.append(f'<path stroke="{config["Aarc-colour"]}"'
                           f' d="{arcA}"/>')
                svg.append(f'<path stroke="{config["Carc-colour"]}"'
                           f' d="{arcC}"/>')
            svg.append('</g>')
        svg.append('</g>\n</svg>')
        return '\n'.join(svg)

    def write_svg(self, filename):
        """Make the SVG image of the tiling and write it to filename."""
        with open(filename, 'w') as f:
            f.write(self.make_svg())
