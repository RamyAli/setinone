"""Reopen every exported file and compare it with product.json. Usage: python check.py models/<product>"""
import json, os, sys
import bpy, numpy as np, ezdxf
from ezdxf import bbox
R = os.path.abspath(sys.argv[1]); C = json.load(open(R+'/product.json')); V = R+'/viewer/'; bad = 0
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import slug
def report(f, got, want, note=''):
    global bad; ok = np.abs(np.array(got)-want).max() < .3; bad += not ok; print('OK  ' if ok else 'FAIL', f, np.round(got, 1), 'cm', note)
for s in C['sizes']:
    want = np.array([s['w'], s['d'], s['h']]); b = f"{C['slug']}-{s['id']}"
    for f in [b+'.glb', b+'.fbx', b+'.obj']+[f"{b}-{slug(c['name'])}.usdz" for c in C['colours']]:
        bpy.ops.wm.read_factory_settings(use_empty=True); e = f.rsplit('.', 1)[1]
        {'glb': bpy.ops.import_scene.gltf, 'fbx': bpy.ops.import_scene.fbx, 'obj': bpy.ops.wm.obj_import, 'usdz': bpy.ops.wm.usd_import}[e](filepath=V+f)
        bpy.context.view_layer.update(); P = np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in bpy.data.objects if o.type == 'MESH'])
        report(f, np.ptp(P, 0)*100, want, f'{len([i for i in bpy.data.images if i.size[0]])} textures')
    d = ezdxf.readfile(V+b+'.dxf'); report(b+'.dxf', np.array(bbox.extents(d.modelspace()).size)/10, want, 'units mm' if d.units == 4 else 'WRONG UNITS')
for f in ['index.html', 'product.json']+[q['src'] for q in json.load(open(V+'product.json'))['images']]:
    if not os.path.exists(V+f): bad += 1; print('FAIL missing', f)
print('ALL OK' if not bad else f'{bad} problems'); sys.exit(bool(bad))
