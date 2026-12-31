# Soto Sofa (Collide): 3D pilot

| File | Contents |
|---|---|
| `soto-sofa-{3,4}-seater-h70.glb` | Main models, about 70 cm high (measured from the shop photos) |
| `soto-sofa-{3,4}-seater-h90.glb` | Same models at the listed 90 cm, for comparison |
| `renders/` | Studio stills, made with the 70 cm models |
| `build.py` | Parametric Blender model and studio |
| `add_variants.py` | Adds the six fabric colours to a GLB (`KHR_materials_variants`) |

Width and depth are as listed: 360 or 260 cm by 100 cm. **Confirm the height before publishing.**
Seat height, arm height and fabric colours are estimates. The back is assumed, because no photo shows it.

## Rebuild

```bash
pip install bpy==5.3.1
python build.py 4 out --photo-height --glb
python add_variants.py out/raw.glb out/colours.json soto-sofa-4-seater-h70.glb
python build.py 4 out --photo-height --colour Oyster --views hero,front,side,back,detail
```
