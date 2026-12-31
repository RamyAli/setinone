"""Add the six fabric colours to a GLB as KHR_materials_variants. Usage: add_variants.py raw.glb colours.json out.glb"""
import json, struct, sys, copy
raw = open(sys.argv[1], 'rb').read(); n = struct.unpack('<I', raw[12:16])[0]
g = json.loads(raw[20:20+n]); rest = raw[20+n:]; cols = json.load(open(sys.argv[2]))
fi = next(i for i, m in enumerate(g['materials']) if 'baseColorTexture' in m['pbrMetallicRoughness'])
for m in g['materials']: m.get('extensions', {}).pop('KHR_materials_sheen', None)   # pale rims on dark fabric in web viewers
g['extensionsUsed'] = [e for e in g.get('extensionsUsed', []) if e != 'KHR_materials_sheen']
base = g['materials'][fi]; ids = {}
for name, c in cols.items():
    if name == base['name']: ids[name] = fi; m = base
    else: m = copy.deepcopy(base); m['name'] = name; ids[name] = len(g['materials']); g['materials'].append(m)
    m['pbrMetallicRoughness']['baseColorFactor'] = [*c, 1]
    m['normalTexture']['scale'] = .3 if name == 'Pearl River' else 1
    if name == 'Pearl River': m['pbrMetallicRoughness'].pop('baseColorTexture')  # smooth cloth
names = list(cols)
g.setdefault('extensions', {})['KHR_materials_variants'] = {'variants': [{'name': x} for x in names]}
g['extensionsUsed'] = sorted(set(g.get('extensionsUsed', [])) | {'KHR_materials_variants'})
for me in g['meshes']:
    for p in me['primitives']:
        if p.get('material') == fi:
            p.setdefault('extensions', {})['KHR_materials_variants'] = {'mappings': [{'material': ids[x], 'variants': [i]} for i, x in enumerate(names)]}
j = json.dumps(g, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4)
open(sys.argv[3], 'wb').write(struct.pack('<4sII', b'glTF', 2, 20+len(j)+len(rest))+struct.pack('<I4s', len(j), b'JSON')+j+rest)
