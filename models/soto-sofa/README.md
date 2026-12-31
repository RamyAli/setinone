# Soto Sofa (Collide): 3D pilot

| Path | Contents |
|---|---|
| `viewer/` | Website-ready viewer: upload the whole folder. Includes every download file |
| `viewer/*-h70.glb` | Main models, about 70 cm high (measured from the shop photos), six colour variants |
| `viewer/*.usdz` | iPhone and iPad AR, one file per colour |
| `viewer/*.dxf`, `*.obj`, `*.fbx` | CAD and 3D programs (DXF in mm, OBJ in m) |
| `renders/` | Studio stills, made with the 70 cm models |
| `build.py` | Parametric Blender model, exports and studio |
| `outline.py` | Traces the front, side and top outline drawing from the GLB models |
| `add_variants.py` | Adds the six fabric colours to a GLB (`KHR_materials_variants`) |

Width and depth are as listed: 360 or 260 cm by 100 cm. The models use 70 cm high (measured from photos), not the 90 cm on the product page.
Confirm it with the brand when possible.
Seat height, arm height and fabric colours are estimates. The back is assumed, because no photo shows it.

On your own website the viewer gives phones the USDZ or GLB directly; other downloads are ZIP files.

## Rebuild

```bash
pip install bpy==5.3.1 ezdxf==1.4.5
python build.py 4 out --photo-height --glb --formats
python add_variants.py out/raw.glb out/colours.json viewer/soto-sofa-4-seater-h70.glb
python build.py 4 out --photo-height --colour Oyster --views hero,front,side,back,detail
```
