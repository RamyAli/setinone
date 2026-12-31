"""Trace front, side and top outlines (cm) of the GLB models into viewer/outline.json. Usage: outline.py viewer_dir"""
import bpy, sys, json, numpy as np
def hull(P):
    P = sorted(set(map(tuple, np.round(P, 1).tolist())))
    def half(Q):
        h = []
        for p in Q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    return half(P)+half(P[::-1])
out = {}
for n in '34':
    for h in ('70', '90'):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.gltf(filepath=f'{sys.argv[1]}/soto-sofa-{n}-seater-h{h}.glb'); bpy.context.view_layer.update()
        G = {'Leg': [], 'Arm': [], 'Sea': [], 'Bac': []}; w = 180 if n == '4' else 130
        for o in bpy.data.objects:
            if o.type == 'MESH' and o.name[:3] in G:
                G[o.name[:3]].append(np.array([o.matrix_world @ v.co for v in o.data.vertices])*100+[w, 50, 0])
        # painter's order, far to near; screen y points down
        views = {'front': (['Leg', 'Bac', 'Arm', 'Sea'], lambda p: np.c_[p[:, 0], int(h)-p[:, 2]]),
                 'side': (['Leg', 'Bac', 'Arm'], lambda p: np.c_[p[:, 1], int(h)-p[:, 2]]),
                 'top': (['Sea', 'Arm', 'Bac'], lambda p: np.c_[p[:, 0], 100-p[:, 1]])}
        out[n+h] = {v: [['L' if g == 'Leg' else '', ''.join(('M' if i == 0 else 'L')+f'{x:g} {y:g}' for i, (x, y) in enumerate(hull(f(p))))+'Z']
                        for g in gs for p in G[g]] for v, (gs, f) in views.items()}
json.dump(out, open(f'{sys.argv[1]}/outline.json', 'w'), separators=(',', ':'))
