"""Build everything for one product. Usage:
  python pipeline.py models/<product>            all files, images and the viewer page
  python pipeline.py models/<product> --draft    fast, small images to check the shape first
  python pipeline.py models/<product> --only files|images|page
  python pipeline.py models/<product> --resume   after an interruption: keep finished full-size images
Reads product.json and model.py from the product folder and writes to its viewer/ folder."""
import argparse, copy, importlib.util, json, math, os, shutil, struct, subprocess, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ap = argparse.ArgumentParser(); ap.add_argument('product'); ap.add_argument('--draft', action='store_true'); ap.add_argument('--resume', action='store_true')
ap.add_argument('--only', choices=['files', 'images', 'page']); ap.add_argument('--worker', nargs=2, help=argparse.SUPPRESS)
A = ap.parse_args(); ROOT = os.path.abspath(A.product); C = json.load(open(ROOT+'/product.json')); OUT = ROOT+'/viewer'; os.makedirs(OUT, exist_ok=True)
VIEWS = ['angle', 'front', 'side', 'back', 'top', 'detail']

def page():
    """Copy the viewer template and write its data: settings, measured geometry, and real download sizes."""
    shutil.copy(HERE+'/../assets/viewer.html', OUT+'/index.html'); from html import escape
    h = open(OUT+'/index.html').read().replace('__NAME__', escape(C['name'])); open(OUT+'/index.html', 'w').write(h)
    D = copy.deepcopy(C); D['bytes'] = {}; D['tile_cm'] = 100 if C.get('surface') == 'wood' else 25
    for s in D['sizes']: s.update(json.load(open(f"{ROOT}/.build/{s['id']}.json")))
    for f in sorted(os.listdir(OUT)):
        if f.startswith(C['slug']) and not f.endswith('.png'):
            b = open(f'{OUT}/{f}', 'rb').read(); D['bytes'][f] = [len(b), len(zlib.compress(b, 6))]
    D['extra_textures'] = [f for f in D['bytes'] if f.endswith('-texture-leather-normal.jpg')]
    im = []
    for v in VIEWS: im.append({'src': f'image-{v}.jpg', 'caption': v.capitalize() if v != 'detail' else 'Close-up'})
    for i, e in enumerate(C.get('extra_images', [])): im.append({'src': f'image-extra-{i+1}.jpg', 'caption': e['caption']})
    D['images'] = [q for q in im if os.path.exists(f"{OUT}/{q['src']}")]
    json.dump(D, open(OUT+'/product.json', 'w'), indent=1); print('page ready:', OUT+'/index.html')

if not A.worker:
    def run(*jobs):
        ps = [subprocess.Popen([sys.executable, __file__, ROOT, '--worker', *j]+(['--draft'] if A.draft else [])+(['--resume'] if A.resume else [])) for j in jobs]
        if any([p.wait() for p in ps]): sys.exit('A build step failed; see the error above.')
    ids = [s['id'] for s in C['sizes']]
    if A.only in (None, 'files'):
        for i in range(0, len(ids), 2): run(*[(q, 'files') for q in ids[i:i+2]])     # two at a time is enough for 4 cores
    if A.only in (None, 'images'):                                                   # rendering already uses every core
        run((C.get('image_size', ids[0]), 'images'))
        for i, e in enumerate(C.get('extra_images', [])): run((e['size'], f'extra-{i}'))
    page(); sys.exit()

# ---------------------------------------------------------------- worker: one size, one job
import bpy, numpy as np
import kit
from kit import Kit, surface_maps, lin, slug
sid, job = A.worker; S = next(s for s in C['sizes'] if s['id'] == sid); BASE = f"{OUT}/{C['slug']}-{sid}"; TMP = ROOT+'/.build'; os.makedirs(TMP, exist_ok=True)
extra = C['extra_images'][int(job[6:])] if job.startswith('extra') else None
COL = {c['name']: c for c in C['colours']}; DEF = extra['colour'] if extra else C['default_colour']
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
alb, nrm = surface_maps(C.get('surface', 'weave')); alb = alb.mean()+(alb-alb.mean())*C.get('texture_strength', 1); alin = ((alb+.055)/1.055)**2.4; MEAN = float(alin.mean())
smooth = lambda n: COL[n].get('smooth', False) or C.get('surface') == 'plain'

def image(name, arr, colour, folder):
    n = arr.shape[0]; im = bpy.data.images.new(name+'_tmp', n, n); im.colorspace_settings.name = 'Non-Color'
    if arr.ndim == 2: arr = np.repeat(arr[..., None], 3, -1)
    im.pixels.foreach_set(np.concatenate([arr, np.ones((n, n, 1))], -1).astype('f4').ravel())
    im.filepath_raw = f'{folder}/{name}.jpg'; im.file_format = 'JPEG'; im.save(quality=88)
    r = bpy.data.images.load(f'{folder}/{name}.jpg'); r.colorspace_settings.name = 'sRGB' if colour else 'Non-Color'; return r

def tinted(n):
    c = np.array(lin(COL[n]['rgb'])); a = np.ones_like(alin)[..., None]*c if smooth(n) else np.clip(alin[..., None]*c/MEAN, 0, 1)
    return np.where(a > .0031308, 1.055*np.maximum(a, 1e-9)**(1/2.4)-.055, a*12.92)

mat = bpy.data.materials.new(DEF); mat.use_nodes = True; N, L = mat.node_tree.nodes, mat.node_tree.links
bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); bs.inputs['Roughness'].default_value = C.get('roughness', .95 if C.get('surface', 'weave') == 'weave' else .5)
tex, tn, nm = N.new('ShaderNodeTexImage'), N.new('ShaderNodeTexImage'), N.new('ShaderNodeNormalMap')
L.new(tex.outputs[0], bs.inputs['Base Color']); L.new(tn.outputs[0], nm.inputs[1]); L.new(nm.outputs[0], bs.inputs['Normal'])
def paint(n, folder):
    tex.image = image(f"{C['slug']}-texture-{slug(n)}", tinted(n), True, folder); mat.name = n; nm.inputs[0].default_value = .3 if smooth(n) else 1

spec = importlib.util.spec_from_file_location('model', ROOT+'/model.py'); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
own = OUT if job == 'files' else f'{TMP}/render'; os.makedirs(own, exist_ok=True)
k = Kit(mat, lambda n, arr: image(f"{C['slug']}-texture-{n}", arr, False, own)); mod.build(k, S); parts = k.parts; W, D, H = S['w']/100, S['d']/100, S['h']/100
P = [np.array([v.co for v in o.data.vertices]) for o in parts]; lo = np.min([p.min(0) for p in P], 0); hi = np.max([p.max(0) for p in P], 0)
got = (hi-lo)*100; want = np.array([S['w'], S['d'], S['h']]); drift = np.abs(got/want-1).max()
if drift > .05: print(f'WARNING {sid}: model.py built {got.round(1)} cm but product.json says {want}; stretching {drift:.0%} distorts the shape, so fix model.py')
root = bpy.data.objects.new(slug(C['name']+' '+sid), None); sc.collection.objects.link(root)
for i, o in enumerate(parts):
    P[i] = (P[i]-lo)/(hi-lo)*[W, D, H]-[W/2, D/2, 0]; o.data.vertices.foreach_set('co', P[i].astype('f4').ravel()); o.data.update(); o.parent = root
ALL = np.concatenate(P); print(f'{sid}: {((ALL.max(0)-ALL.min(0))*100).round(1)} cm, {sum(len(p.vertices)-2 for o in parts for p in o.data.polygons)} triangles', flush=True)

def outline():
    def hull(Q):
        Q = sorted(set(map(tuple, np.round(Q, 1).tolist())))
        def half(R):
            h = []
            for p in R:
                while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
                h.append(p)
            return h[:-1]
        return half(Q)+half(Q[::-1])
    out = {}; cm = [p*100+[S['w']/2, S['d']/2, 0] for p in P]
    line = {i: ((np.array(o['path']).reshape(-1, 3)-lo)/(hi-lo)*[W, D, H])*100 for i, o in enumerate(parts) if 'path' in o}       # tubes are drawn as a line, not filled
    # painter's order: far parts first. key = how close the part comes to the viewer
    for v, f, key in (('front', lambda p: np.c_[p[:, 0], S['h']-p[:, 2]], lambda p: -p[:, 1].min()),
                      ('side', lambda p: np.c_[p[:, 1], S['h']-p[:, 2]], lambda p: -p[:, 0].min()),
                      ('top', lambda p: np.c_[p[:, 0], S['d']-p[:, 1]], lambda p: p[:, 2].max())):
        svg = lambda pts, end: ''.join(('M' if q == 0 else 'L')+f'{x:g} {y:g}' for q, (x, y) in enumerate(pts))+end
        out[v] = [[2, svg(np.round(f(line[i]), 1).tolist(), '')] if i in line else [0 if parts[i].data.materials[0] == mat else 1, svg(hull(f(cm[i])), 'Z')] for i in sorted(range(len(cm)), key=lambda i: round(key(cm[i]), 1))]
    return out

if job == 'files':
    top = ALL[ALL[:, 2] > H-.02]                      # where the height line attaches
    json.dump({'outline': outline(), 'top': [round(float(np.abs(top[:, 0]).max()), 3), round(float(-top[:, 1].mean()), 3)]}, open(f'{TMP}/{sid}.json', 'w'))
    # web model: contact shadows in vertex colours, one shared texture tinted per colour
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 64
    w = bpy.data.worlds.new('AO'); sc.world = w; w.light_settings.distance = .25
    for o in parts:
        at = o.data.color_attributes.new('AO', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = at
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); a = np.empty(len(at.data)*4, 'f4'); at.data.foreach_get('color', a); a = a.reshape(-1, 4); a[:, :3] = np.clip(a[:, :3], 0, 1)
        if 'loop' in o:                               # even out noise along a cushion
            g = a[:-2, 0].reshape(-1, o['loop']).copy(); m = g[12:-12]; g[12:-12] = .15*m+.85*m.mean(0)
            for _ in range(2): g = (np.roll(g, 1, 1)+2*g+np.roll(g, -1, 1))/4
            g[1:-1] = (g[:-2]+2*g[1:-1]+g[2:])/4; a[:-2, :3] = g.reshape(-1, 1)
        else: a[:, :3] = .55+.45*a[:, :3]             # few vertices: one hidden corner would blacken a whole face
        a[:, :3] = a[:, :3]**1.3; a[:, 3] = 1; at.data.foreach_set('color', a.ravel())
    fold = f'{TMP}/{sid}'; os.makedirs(fold, exist_ok=True); tn.image = image(C['slug']+'-texture-normal', nrm, False, fold)
    tex.image = image('albedo', alb, True, fold); mat.name = DEF
    bpy.ops.export_scene.gltf(filepath=f'{TMP}/{sid}.glb', export_image_format='JPEG', export_jpeg_quality=85, export_yup=True, export_vertex_color='ACTIVE', export_apply=True)
    raw = open(f'{TMP}/{sid}.glb', 'rb').read(); n = struct.unpack('<I', raw[12:16])[0]; g = json.loads(raw[20:20+n]); rest = raw[20+n:]
    fi = next(i for i, m in enumerate(g['materials']) if m['name'] == DEF); b0 = g['materials'][fi]; ids = {}
    for c in COL:
        if c == DEF: m = b0; ids[c] = fi
        else: m = copy.deepcopy(b0); m['name'] = c; ids[c] = len(g['materials']); g['materials'].append(m)
    for c, i in ids.items():
        m = g['materials'][i]; pb = m['pbrMetallicRoughness']; m['normalTexture']['scale'] = .3 if smooth(c) else 1
        pb['baseColorFactor'] = [*(lin(COL[c]['rgb']) if smooth(c) else [min(1, v/MEAN) for v in lin(COL[c]['rgb'])]), 1]
        if smooth(c): pb.pop('baseColorTexture', None)
    for i, m in enumerate(g['materials']):            # web viewers light evenly, so leather and lacquer look wetter than in the studio
        pb = m['pbrMetallicRoughness']
        if i not in ids.values() and pb.get('metallicFactor', 1) < .5: pb['roughnessFactor'] = min(1, pb.get('roughnessFactor', 1)+.28)
    X = 'KHR_materials_variants'; g.setdefault('extensions', {})[X] = {'variants': [{'name': c} for c in COL]}; g['extensionsUsed'] = sorted(set(g.get('extensionsUsed', []))|{X})
    for me in g['meshes']:
        for p in me['primitives']:
            if p.get('material') == fi: p.setdefault('extensions', {})[X] = {'mappings': [{'material': ids[c], 'variants': [i]} for i, c in enumerate(COL)]}
    j = json.dumps(g, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4)
    open(BASE+'.glb', 'wb').write(struct.pack('<4sII', b'glTF', 2, 20+len(j)+len(rest))+struct.pack('<I4s', len(j), b'JSON')+j+rest)
    # phone, CAD and 3D-program files
    tn.image = image(C['slug']+'-texture-normal', nrm, False, OUT)
    for o in parts: o.data.color_attributes.remove(o.data.color_attributes['AO'])
    for c in [c for c in COL if c != DEF]+[DEF]:      # default last: FBX and OBJ carry it
        paint(c, OUT); bpy.ops.wm.usd_export(filepath=f'{BASE}-{slug(c)}.usdz', root_prim_path='/Product', export_animation=False, export_lights=False, export_cameras=False, export_custom_properties=False, convert_world_material=False,
            export_normals=True, export_uvmaps=True, convert_orientation=True, export_global_forward_selection='NEGATIVE_Z', export_global_up_selection='Y')
    for im in [i for i in bpy.data.images if i.users == 0]: bpy.data.images.remove(im)
    bpy.ops.export_scene.fbx(filepath=BASE+'.fbx', path_mode='COPY', embed_textures=True, bake_anim=False, object_types={'EMPTY', 'MESH'}, mesh_smooth_type='FACE')
    bpy.ops.wm.obj_export(filepath=BASE+'.obj', path_mode='STRIP', export_materials=True)
    import ezdxf                                      # light 3D mesh for CAD: millimetres, Z up, one block
    dx = ezdxf.new('R2010'); dx.units = ezdxf.units.MM; bn = slug(C['slug']+' '+sid).upper().replace('-', '_'); bk = dx.blocks.new(bn); dx.layers.add('PRODUCT_MAIN', color=9); dx.layers.add('PRODUCT_DETAIL', color=250)
    for o in parts:
        if len(o.data.vertices) > 1500: o.modifiers.new('D', 'DECIMATE').ratio = .22
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); mb = ezdxf.render.MeshBuilder()
        mb.vertices = [ezdxf.math.Vec3(*[round(q*1000, 1) for q in v.co]) for v in me.vertices]; mb.faces = [tuple(t.vertices) for t in me.loop_triangles]
        mb.render_polyface(bk, dxfattribs={'layer': 'PRODUCT_MAIN' if o.data.materials[0] == mat else 'PRODUCT_DETAIL'})
    dx.modelspace().add_blockref(bn, (0, 0)); dx.saveas(BASE+'.dxf'); print(sid, 'files done', flush=True)
else:                                                 # square studio images, camera fitted to the product
    fold = f'{TMP}/render'; os.makedirs(fold, exist_ok=True); tn.image = image('normal', nrm, False, fold); paint(DEF, fold)
    if C.get('surface', 'weave') == 'weave': bs.inputs['Sheen Weight'].default_value = .12
    from mathutils import Vector
    bg = k.material('Studio', (220, 218, 215), .9); R = max(W, D, H); m = R/3.6*1.0; m = max(m, .3)
    prof = [(-60*m, 0)]+[(2.4*m+R/2+1.5*m*math.sin(t), 1.5*m-1.5*m*math.cos(t)) for t in np.linspace(0, math.pi/2, 16)]+[(3.9*m+R/2, 40*m)]
    me = bpy.data.meshes.new('Cyc'); me.from_pydata([(x, y, z) for y, z in prof for x in (-60*m, 60*m)], [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)])
    me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(bg); cyc = bpy.data.objects.new('Cyc', me); sc.collection.objects.link(cyc)
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (1, 1, 1, 1); b.inputs[1].default_value = .4
    cam = bpy.data.cameras.new('C'); co = bpy.data.objects.new('C', cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = 70; cam.clip_end = 500
    sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 16 if A.draft else 40; c.adaptive_threshold = .02; c.use_denoising = True; c.max_bounces = 5
    sc.view_settings.view_transform = 'Standard'; px = 480 if A.draft else 1600; sc.render.resolution_x = sc.render.resolution_y = px
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90
    DIR = {'angle': (-.55, -.8, .28), 'front': (0, -1, .13), 'side': (-1, 0, .13), 'back': (.55, .8, .28), 'top': (0, 0, 1), 'detail': (-.62, -.72, .36)}
    def frame(v, fill=.84):
        """Move the camera until the product fills `fill` of the square and sits in its centre."""
        d = Vector(DIR[v]).normalized(); q = (-d).to_track_quat('-Z', 'Y') if v != 'top' else Vector((0, 0, -1)).to_track_quat('-Z', 'Y'); M = np.array(q.to_matrix())
        cam.lens = 150 if v == 'side' and W > D else 70; Q = ALL   # long products look distorted end-on through a short lens
        if v == 'detail': Q = ALL[(ALL[:, 0] < -W/2+min(W, max(.45*W, .5*R*.5))) & (ALL[:, 1] < D/2)]; fill = 1.0
        L_ = Q@M; t = 18/cam.lens; cx, cy = 0., 0.; z = L_[:, 2].max()+R       # camera-space points, camera at (cx, cy, z)
        for _ in range(40):
            dz = z-L_[:, 2]; u, vv = (L_[:, 0]-cx)/dz/t, (L_[:, 1]-cy)/dz/t; span = max(np.ptp(u), np.ptp(vv))/2; mid = dz.mean()*t
            cx += (u.max()+u.min())/2*mid; cy += (vv.max()+vv.min())/2*mid; z += (span/fill-1)*dz.min()*.8
        co.rotation_euler = q.to_euler(); co.location = Vector(M@np.array([cx, cy, z]))
    def area(loc, size, power):
        l = bpy.data.lights.new('A', 'AREA'); l.size = size*m; l.energy = power*m*m; o = bpy.data.objects.new('A', l); o.location = Vector(loc)*m
        o.rotation_euler = (Vector((0, 0, H/2))-o.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); return o
    lights = []
    for v in ([extra['view']] if extra else VIEWS):
        name = f'image-extra-{int(job[6:])+1}' if extra else f'image-{v}'; dst = f'{OUT}/{name}.jpg'
        if A.resume and os.path.exists(dst) and bpy.data.images.load(dst).size[0] == px: print('image', name, 'kept', flush=True); continue
        for o in lights: bpy.data.objects.remove(o)
        f = -1 if v == 'back' else 1; cyc.rotation_euler = (0, 0, {'back': math.pi, 'side': -math.pi/2}.get(v, 0))
        up = max(0, H/m-1)                            # lift the lights for tall products
        lights = [area((-3.5*f, -3.5*f, 4.2+up), 2.4, 265), area((4.5*f, -3*f, 2.6+up), 3, 72), area((0, 1.2*f, 4.5+up), 3, 88)]
        frame(v); sc.render.filepath = dst; bpy.ops.render.render(write_still=True); print('image', name, 'done', flush=True)
