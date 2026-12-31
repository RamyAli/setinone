# model.py

Define `build(k, size)`. Metres, floor at z=0, front of the product at y=0 going back to y=depth, x centred on 0.
`size` holds the entry from `product.json` in cm. Name parts clearly: architects and 3D artists see the names.

```python
def build(k, size):
    W, D, H = size['w']/100, size['d']/100, size['h']/100
    k.block('Top', -W/2, W/2, 0, D, H-.035, H, r=.008)
    brass = k.material('Brass', (190, 150, 80), .3, 1.)
    k.cylinder('Leg', -W/2+.08, .05, 0, H-.035, .018, .03, mat=brass, top=(-W/2+.19, .13))
```

| Kit part | For |
|---|---|
| `k.cushion(name, x0, x1, y0, y1, z0, z1, radii, ends, puff)` | Seats, backs, arms, mattresses, headboards. `radii`: front-bottom, back-bottom, back-top, front-top |
| `k.pillow(name, c, U, V, a, b, t, fill, ear, channels, floor, tuck)` | Soft, plump cushions with pointed corners, a seam all round and stitched channels. See `models/dune-harmony-sofa`: seats lie flat (U, V horizontal), backs and arms stand upright (V close to vertical, `tuck` rounds the feet) |
| `k.block(name, x0, x1, y0, y1, z0, z1, r)` | Table tops, panels, frames, drawers. `r` rounds the edges |
| `k.cylinder(name, x, y, z0, z1, r0, r1, top)` | Legs, poles, round bases. `r1` tapers, `top` leans |
| `k.lathe(name, [(radius, z), ...], x, y)` | Vases, lamp shades, pedestals, bowls: anything turned. List points bottom to top |
| `k.material(name, rgb, rough, metal)` | Legs, metal, stone. Pass as `mat=`; without it a part takes the changing colour |
| `k.roll(name, path, a, z0, z1, rtop, ends, span, slot)` | Padding that follows a curve seen from above: arms that turn into the back, tub chairs, curved sofas. Heights and widths may change along the way. See `models/neospace-2-seater-sofa` |
| `k.dent(part, marks, radius, depth, direction)` | Buttons and stitched lines pressed into a cushion (make it with `div=40`). See `models/reedo-2-seater-sofa` |
| `k.tilt(part, y, z, degrees)` | Leans a finished part back |
| `k.tube(name, points, r, bend)` | Bent metal tube: side frames, sled legs, handles. Drawn as a line in the outline. See `models/cove-lounge-chair` |
| `k.leather(name, rgb, rough, grain)` | Leather with a visible grain. Pass as `mat=` |
| `k.add(obj, mat)` | Any mesh made with Blender itself (curves converted to mesh, an imported brand file) |

What made Soto look right:

- Measure each part as a share of the total in the front, side and top photos, then turn it into cm. Check that modules
  agree across sizes: the 101 cm Soto seat explains both the 360 and the 260 cm sofa.
- Real edges are never sharp. Upholstery corners are 3-17 cm, wood 2-8 mm.
- Leave 1-2 mm between modules so seams read as shadow lines.
- `puff` of 5-15 mm gives a filled look. More looks inflated.
- Build to the listed size. The pipeline makes the last small correction and warns above 5%.
- Outlines use each part's outer hull, so split an L-shape or a ring into several simple parts.

With two materials, let the textured cloth be the main material and pass the leather or metal as `mat=`: only the main
material has a texture, so the exports stay simple. If the page offers one colour, the colour control hides itself.

For a brand's own 3D file: import it inside `build`, turn it so the front faces -Y, scale to metres, and pass each mesh to
`k.add`. Keep it under about 150,000 triangles so phones stay smooth.
