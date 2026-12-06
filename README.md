# penrose

Penrose's P3 tiling, by thick and thin rhombs, drawn as SVG images. The module `penrose.py` needs only Python's standard library. It makes a tiling by the deflation of Robinson triangles, draws it with or without Penrose's matching arcs, and checks that the arcs match. The method and the code are described in two posts on scipython.com: [Penrose tiling: introduction and method](https://scipython.com/blog/penrose-tiling-1/) and [Penrose tiling: implementation](https://scipython.com/blog/penrose-tiling-2/).

![A decagonal Penrose tiling whose thick rhombs shade from red at its centre to yellow at its edge, and whose thin rhombs shade the opposite way](example4.png)

## Usage

```python
import math
from penrose import PenroseP3, BtileL, phi

# A B_L triangle with unit sides, its base centred on the origin.
tiling = PenroseP3(ngen=5, config={'draw-arcs': True})
tiling.set_initial_tiles([BtileL(-phi / 2, 1j * math.sin(math.pi / 5), phi / 2)])
tiling.make_tiling()
tiling.write_svg('tiling.svg')
assert not tiling.mismatches()
```

The vertices of the triangles are complex numbers, `x + iy`; `A` and `C` are at the ends of the base and `B` is the apex. Each example writes an SVG image of the same name, which a web browser can display:

```bash
python example4.py
```

| Program | Tiling |
| --- | --- |
| `example1.py` | a single B<sub>L</sub> triangle and its reflection, deflated five times |
| `example2.py` | a "sun" of ten B<sub>S</sub> triangles |
| `example3.py` | a five-pointed star of ten B<sub>L</sub> triangles, with its arcs |
| `example4.py` | a sun coloured by distance from its centre (above) |
| `example5.py` | the arcs of a star, without its tiles |
| `example6.py` | a sun in shades of grey |
| `example7.py` | two B<sub>L</sub> triangles, in a wide image |
| `example8.py` | a sun with tiles in random colours, and its arcs |

The tests are run with

```bash
python test_penrose.py
```

or with pytest.

## Configuration

The appearance of the image is set by the dictionary `config`, whose items replace these defaults. Widths are fractions of the side of a tile.

| Key | Default | Meaning |
| --- | --- | --- |
| `width`, `height` | `'100%'` | the size of the SVG image |
| `margin` | `0.02` | the margin around the tiles, as a fraction of the tiling's width |
| `draw-tiles` | `True` | draw the tiles |
| `draw-rhombuses` | `True` | draw rhombs; if `False`, draw the Robinson triangles |
| `stroke-colour` | `'#fff'` | the colour of the tiles' edges |
| `base-stroke-width` | `0.05` | the width of the tiles' edges |
| `tile-opacity` | `0.6` | the opacity of the tiles' fill |
| `Ltile-colour`, `Stile-colour` | `'#0035f3'`, `'#08f'` | the colours of the thick and thin rhombs, or functions of a triangle that return them |
| `random-tile-colours` | `False` | colour each tile at random |
| `draw-arcs` | `False` | draw the matching arcs |
| `arc-radius` | `0.25` | ρ: the arcs have radii 1 − ρ and ρ on the thick rhomb, and ρ on the thin; anything but 0.5 |
| `arc-stroke-width` | `0.05` | the width of the arcs |
| `Aarc-colour`, `Carc-colour` | `'#f00'`, `'#00f'` | the colours of the arcs about the vertices A and C (`'none'` to leave them out) |
| `reflect-x` | `True` | add the tiling's reflection in the x-axis |
| `rotate` | `0` | rotate the tiling anticlockwise by this angle, in radians |
| `flip-y`, `flip-x` | `False` | reflect the tiling in the y-axis, then in the x-axis, after any rotation |

## Changes in 2026

- The arcs crossed the edges at their midpoints, which does not enforce the matching rules. They now cross them at a distance ρ from one end (`arc-radius`), as the matching rules require, and are drawn after all the tiles, so that none is hidden.
- `inflate` is now `deflate`, the more usual name for dividing tiles into smaller ones.
- `PenroseP3(scale, ngen, config)` is now `PenroseP3(ngen, config)`: the image's `viewBox` is fitted to the tiles, and widths are fractions of a tile's side.
- The y-axis points up the page, not down.
- `mismatches` lists the edges at which the arcs do not match.
- Random tile colours were sometimes invalid (`#e8`, for example). Duplicate rhombs are now found by rounding their centres, rather than by comparing neighbours in sorted order.
- The examples are renumbered to follow the blog posts.

## Licence

GNU General Public License, version 2: see `LICENSE`.
