"""Soto Sofa (Collide) - parametric Blender model.

Usage: python build.py <3|4> <out_dir> [--draft] [--views front,hero,...] [--colour Oyster]
Units are metres. Front of the sofa faces -Y.
"""
import bpy, sys, os, math, argparse
import numpy as np
from mathutils import Vector, noise

ap = argparse.ArgumentParser()
ap.add_argument('size', choices=['3', '4']); ap.add_argument('out')
ap.add_argument('--draft', action='store_true'); ap.add_argument('--views', default='')
ap.add_argument('--colour', default='Oyster'); ap.add_argument('--glb', action='store_true')
ap.add_argument('--formats', action='store_true', help='USDZ per colour, FBX, OBJ, DXF and fabric textures')
ap.add_argument('--photo-height', action='store_true', help='about 70 cm, as measured from the product photos, instead of the listed 90')
A = ap.parse_args(); OUT = os.path.abspath(A.out); os.makedirs(OUT, exist_ok=True)

# Listed on the product page
WIDTH = {'3': 2.60, '4': 3.60}[A.size]; DEPTH, HEIGHT = 1.00, 0.90
SEATS = {'3': 2, '4': 3}[A.size]          # upholstered seat modules visible in the photos
# Estimated from the product photos
ARM_W, ARM_H, SEAT_H, LEG_H, BACK_T = 0.29, 0.645, 0.49, 0.05, 0.33
if A.photo_height: HEIGHT, ARM_H, SEAT_H = 0.70, 0.53, 0.43
# sRGB; swatch averages from the product page (Pearl River from the sofa photo)
COLOURS = {'Pearl River': (196, 188, 181), 'Oyster': (153, 147, 142), 'Oat': (140, 133, 124),
           'Steel': (117, 115, 114), 'Coffee': (89, 83, 78), 'Sage Grey': (155, 157, 154)}
TILE = 0.25

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
lin = lambda c: tuple(((v/255+.055)/1.055)**2.4 if v > 10 else v/255/12.92 for v in c)

def fabric_maps(n=1024, threads=64):
    """Tileable chunky weave: greyscale albedo and normal map."""
    rng = np.random.default_rng(7)
    def tn(cut):  # tileable smooth noise in about [-1, 1]
        f = np.fft.fftfreq(n)*n; r = np.hypot(*np.meshgrid(f, f))
        a = np.fft.ifft2(np.fft.fft2(rng.standard_normal((n, n)))*np.exp(-(r/cut)**2)).real
        return a/a.std()/2
    y, x = np.mgrid[0:n, 0:n]/n*threads
    x = x+.30*tn(24)+.10*tn(90); y = y+.30*tn(24)+.10*tn(90)
    ix, iy = np.floor(x).astype(int) % threads, np.floor(y).astype(int) % threads
    fx, fy = x % 1, y % 1
    up = (ix+iy) % 2 == 0
    across, along = np.where(up, fx, fy), np.where(up, fy, fx)
    h = np.sqrt(np.clip(1-(2*across-1)**2, 0, 1))*(.45+.55*np.sin(np.pi*along))
    h = h+.10*tn(200)
    cell = rng.normal(0, 1, (threads, threads))[iy, ix]
    warp, weft = rng.normal(0, 1, threads)[ix], rng.normal(0, 1, threads)[iy]
    alb = .80+.15*(h-.6)+.055*cell+.010*np.where(up, warp, weft)+.03*tn(200)
    alb = np.clip(alb, .35, 1)
    k = 5.0
    dx = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*k/2; dy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*k/2
    nz = 1/np.sqrt(dx*dx+dy*dy+1)
    return alb, np.stack([-dx*nz*.5+.5, -dy*nz*.5+.5, nz*.5+.5], -1)

def image(name, arr, colour):
    if arr.ndim == 2: arr = np.repeat(arr[..., None], 3, -1)
    n = arr.shape[0]; im = bpy.data.images.new(name, n, n)
    im.colorspace_settings.name = 'sRGB' if colour else 'Non-Color'
    im.pixels.foreach_set(np.concatenate([arr, np.ones((n, n, 1))], -1).astype('f4').ravel())
    im.filepath_raw = f'{OUT}/{name}.png'; im.file_format = 'PNG'; im.save(); im.pack(); return im

alb, nrm = fabric_maps(); ALB_MEAN = float(((alb+.055)/1.055).__pow__(2.4).mean())
IM_A, IM_N = image('soto_fabric_albedo', alb, True), image('soto_fabric_normal', nrm, False)

def principled(name, rgb, rough):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m, b

def fabric(name):
    m, b = principled(name, (1, 1, 1), .95); N, L = m.node_tree.nodes, m.node_tree.links
    ta = N.new('ShaderNodeTexImage'); ta.image = IM_A
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
    mix.inputs[0].default_value = 1
    plain = name == 'Pearl River'                     # smooth cloth: no melange texture
    mix.inputs[7].default_value = (*[c if plain else min(1, c/ALB_MEAN) for c in lin(COLOURS[name])], 1)
    if plain: mix.inputs[6].default_value = (1, 1, 1, 1)
    else: L.new(ta.outputs[0], mix.inputs[6])
    L.new(mix.outputs[2], b.inputs['Base Color'])
    tn = N.new('ShaderNodeTexImage'); tn.image = IM_N
    nm = N.new('ShaderNodeNormalMap'); nm.inputs[0].default_value = .3 if name == 'Pearl River' else 1
    L.new(tn.outputs[0], nm.inputs[1]); L.new(nm.outputs[0], b.inputs['Normal'])
    b.inputs['Sheen Weight'].default_value = .12; b.inputs['Sheen Roughness'].default_value = .5
    return m

FAB = fabric(A.colour); LEG, _ = principled('Leg', (.012, .012, .013), .38)

ARC = 10
def loop(y0, y1, z0, z1, radii, d=0.):
    """Rounded rectangle in YZ inset by d. radii: front-bottom, back-bottom, back-top, front-top."""
    y0, y1, z0, z1 = y0+d, y1-d, z0+d, z1-d; pts = []
    cor = [(y0, z0, 1, 1, 180), (y1, z0, -1, 1, 270), (y1, z1, -1, -1, 0), (y0, z1, 1, -1, 90)]
    arcs = []
    for (cy, cz, sy, sz, a0), r in zip(cor, radii):
        r = max(r-d, .002)
        arcs.append([(cy+sy*r+r*math.cos(math.radians(a0+90*i/ARC)),
                      cz+sz*r+r*math.sin(math.radians(a0+90*i/ARC))) for i in range(ARC+1)])
    for k in range(4):
        pts += arcs[k]; a, b = np.array(arcs[k][-1]), np.array(arcs[(k+1) % 4][0])
        pts += [tuple(a+(b-a)*i/10) for i in range(1, 10)]
    return np.array(pts)

def cushion(name, x0, x1, y0, y1, z0, z1, radii, rl, rr, puff=.008, bulge=.006, crease=.0025, seed=0):
    """Upholstered block: a YZ profile swept along X with rounded ends rl / rr."""
    base = loop(y0, y1, z0, z1, radii); M = len(base); cen = np.array([(y0+y1)/2, (z0+z1)/2])
    seg = np.linalg.norm(np.roll(base, -1, 0)-base, axis=1); arc = np.r_[0, np.cumsum(seg)]
    rings = []                                        # (x, points)
    for f in (.25, .5, .75, .93):
        p = loop(y0, y1, z0, z1, radii, rl); rings.append((x0-bulge*(1-f*f), cen+(p-cen)*f))
    st = [math.radians(a) for a in (0, 6, 14, 28, 42, 56, 70, 82)]
    st_body = [(x0+rl-rl*math.cos(t), rl-rl*math.sin(t)) for t in st]
    mid = [(x, 0) for x in np.linspace(x0+rl, x1-rr, 22)]
    en_body = [(x1-rr+rr*math.cos(t), rr-rr*math.sin(t)) for t in st][::-1]
    body = st_body+mid+en_body
    for k, (x, d) in enumerate(body):
        p = loop(y0, y1, z0, z1, radii, d); t = (x-x0)/(x1-x0)
        s = puff*(1-(2*t-1)**4)*1. - (crease if k in (1, len(body)-2) else 0)
        nr = np.roll(p, -1, 0)-np.roll(p, 1, 0); nr = np.stack([nr[:, 1], -nr[:, 0]], 1)
        nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-9)
        w = np.where(p[:, 1] < z0+.02, 0, 1)[:, None]  # keep the underside flat
        rings.append((x, p+nr*s*w))
    for f in (.93, .75, .5, .25):
        p = loop(y0, y1, z0, z1, radii, rr); rings.append((x1+bulge*(1-f*f), cen+(p-cen)*f))
    V = [(x, *q) for x, p in rings for q in p]; R = len(rings)
    V += [(x0-bulge, *cen), (x1+bulge, *cen)]; cl, cr = R*M, R*M+1
    bx = np.array([(x, d) for x, d in body]); ul = np.r_[0, np.cumsum(np.hypot(*np.diff(bx, axis=0).T))]
    off = Vector((seed*3.7, seed*1.3, 0)); W = []
    for v in V:                                       # soft, irregular upholstery
        v = Vector(v); n = noise.noise_vector(v*4.5+off)*.0035+noise.noise_vector(v*11+off)*.0011
        W.append(v+n*min(1, max(0, (v.z-z0)/.08)))
    F, UV = [], []
    for i in range(R-1):
        cap = i < 4 or i >= R-5
        for j in range(M):
            jn = (j+1) % M; q = (i*M+j, i*M+jn, (i+1)*M+jn, (i+1)*M+j); F.append(q)
            if cap: UV += [(V[a][1]/TILE, V[a][2]/TILE) for a in q]
            else:
                xa, xb = (ul[min(max(k-4, 0), len(ul)-1)]/TILE+seed*.37 for k in (i, i+1))
                UV += [(xa, arc[j]/TILE), (xa, arc[j+1]/TILE), (xb, arc[j+1]/TILE), (xb, arc[j]/TILE)]
    for j in range(M):
        jn = (j+1) % M
        for q in ((cl, jn, j), (cr, (R-1)*M+j, (R-1)*M+jn)):
            F.append(q); UV += [(V[a][1]/TILE, V[a][2]/TILE) for a in q]
    me = bpy.data.meshes.new(name); me.from_pydata(W, [], F)
    uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', np.array(UV, 'f4').ravel())
    me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    me.materials.append(FAB); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return ob

hw = WIDTH/2; b = LEG_H; parts = []
inner = hw-ARM_W; sw = 2*inner/SEATS
for s, nm in ((-1, 'Arm_L'), (1, 'Arm_R')):
    x0, x1 = sorted((s*hw, s*inner))
    parts.append(cushion(nm, x0, x1, 0, DEPTH, b, ARM_H, (.03, .03, .11, .10),
                         .065 if s < 0 else .045, .045 if s < 0 else .065, puff=.006, seed=s+5))
for i in range(SEATS):
    x0 = -inner+i*sw
    parts.append(cushion(f'Seat_{i+1}', x0+.001, x0+sw-.001, .005, DEPTH-BACK_T+.05, b, SEAT_H-.012,
                         (.02, .02, .03, .115), .028, .028, puff=.014, bulge=.001, seed=i+10))
    parts.append(cushion(f'Back_{i+1}', x0+.001, x0+sw-.001, DEPTH-BACK_T, DEPTH-.004, b, HEIGHT-.010,
                         (.02, .03, .12, .17), .05, .05, puff=.010, bulge=.001, seed=i+20))
xs = [-hw+.075, hw-.075]
for i in range(1, SEATS): xs += [-inner+i*sw-.045, -inner+i*sw+.045]
for k, x in enumerate(xs):
    for y in (.075, DEPTH-.075):
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=.024, radius2=.028, depth=LEG_H+.01,
                                        location=(x, y, (LEG_H+.01)/2))
        o = bpy.context.object; o.name = f'Leg_{k+1}_{"F" if y < .5 else "B"}'; o.data.materials.append(LEG)
        parts.append(o)

# Fit exactly to the listed size, front centre at origin
bpy.context.view_layer.update()
def bounds():
    P = np.array([o.matrix_world @ v.co for o in parts for v in o.data.vertices]); return P.min(0), P.max(0)
lo, hi = bounds(); target = np.array([WIDTH, DEPTH, HEIGHT])
root = bpy.data.objects.new(f'Soto_{A.size}_Seater', None); sc.collection.objects.link(root)
for o in parts:
    M = np.array(o.matrix_world)
    P = np.array([(M @ np.r_[v.co, 1])[:3] for v in o.data.vertices])
    P = (P-lo)/(hi-lo)*target-np.array([WIDTH/2, DEPTH/2, 0])
    o.matrix_world.identity(); o.location = (0, 0, 0)
    o.data.vertices.foreach_set('co', P.astype('f4').ravel()); o.data.update(); o.parent = root
bpy.context.view_layer.update(); lo, hi = bounds()
print('SIZE cm', np.round((hi-lo)*100, 2), 'tris', sum(len(p.vertices)-2 for o in parts for p in o.data.polygons))

if A.formats:
    N, L = FAB.node_tree.nodes, FAB.node_tree.links
    bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); bs.inputs['Sheen Weight'].default_value = 0
    nm = next(n for n in N if n.type == 'NORMAL_MAP'); nt = next(n for n in N if n.type == 'TEX_IMAGE' and n.image == IM_N)
    def jpg(name, arr):                               # write a JPEG and return it as an image datablock
        im = bpy.data.images.new(name+'_tmp', *arr.shape[:2]); im.colorspace_settings.name = 'Non-Color'
        im.pixels.foreach_set(np.concatenate([arr, np.ones((*arr.shape[:2], 1))], -1).astype('f4').ravel())
        im.filepath_raw = f'{OUT}/{name}.jpg'; im.file_format = 'JPEG'; im.save(quality=88)
        return bpy.data.images.load(f'{OUT}/{name}.jpg')
    nj = jpg('soto_fabric_normal', nrm); nj.colorspace_settings.name = 'Non-Color'; nt.image = nj
    alin = ((alb+.055)/1.055)**2.4; slug = lambda n: n.lower().replace(' ', '-')
    tex = N.new('ShaderNodeTexImage'); L.new(tex.outputs[0], bs.inputs['Base Color'])
    base = f'{OUT}/soto-sofa-{A.size}-seater'; order = [n for n in COLOURS if n != 'Oyster']+['Oyster']
    for n in order:                                   # Oyster last: it is the colour of FBX and OBJ
        c = np.array(lin(COLOURS[n])); a = np.ones_like(alin)[..., None]*c if n == 'Pearl River' else np.clip(alin[..., None]*c/ALB_MEAN, 0, 1)
        tex.image = jpg('soto_fabric_'+slug(n), 1.055*a**(1/2.4)-.055); FAB.name = n
        nm.inputs[0].default_value = .3 if n == 'Pearl River' else 1
        bpy.ops.wm.usd_export(filepath=f'{base}-{slug(n)}.usdz', root_prim_path='/SotoSofa', export_animation=False,
            export_lights=False, export_cameras=False, convert_world_material=False, export_normals=True, export_uvmaps=True,
            convert_orientation=True, export_global_forward_selection='NEGATIVE_Z', export_global_up_selection='Y')
    for im in [i for i in bpy.data.images if i.users == 0]: bpy.data.images.remove(im)
    bpy.ops.export_scene.fbx(filepath=base+'.fbx', path_mode='COPY', embed_textures=True, bake_anim=False, object_types={'EMPTY', 'MESH'}, mesh_smooth_type='FACE')
    bpy.ops.wm.obj_export(filepath=base+'.obj', path_mode='STRIP', export_materials=True)
    import ezdxf                                      # light 3D mesh for CAD, millimetres, Z up
    dx = ezdxf.new('R2010'); dx.units = ezdxf.units.MM; bn = f'SOTO_SOFA_{A.size}_SEATER'; bk = dx.blocks.new(bn)
    dx.layers.add('SOFA_FABRIC', color=9); dx.layers.add('SOFA_LEGS', color=250)
    for o in parts:
        leg = o.name[:3] == 'Leg'
        if not leg: m = o.modifiers.new('D', 'DECIMATE'); m.ratio = .22
        dg = bpy.context.evaluated_depsgraph_get(); me = o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles()
        mb = ezdxf.render.MeshBuilder(); mb.vertices = [ezdxf.math.Vec3(*[round(q*1000, 1) for q in v.co]) for v in me.vertices]
        mb.faces = [tuple(t.vertices) for t in me.loop_triangles]
        mb.render_polyface(bk, dxfattribs={'layer': 'SOFA_LEGS' if leg else 'SOFA_FABRIC'})
        if not leg: o.modifiers.clear()
    dx.modelspace().add_blockref(bn, (0, 0)); dx.saveas(base+'.dxf')
if A.glb:
    # Bake contact shadows into vertex colours so seams read as dark in real-time viewers
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 64
    w = bpy.data.worlds.new('AO'); sc.world = w; w.light_settings.distance = .25
    for o in parts:
        at = o.data.color_attributes.new('AO', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = at
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
        a = np.empty(len(at.data)*4, 'f4'); at.data.foreach_get('color', a); a = a.reshape(-1, 4)
        a[:, :3] = np.clip(a[:, :3], 0, 1)
        if o.name[:3] != 'Leg':                       # even out noise along the cushion length
            M = 4*(ARC+1)+36; g = a[:-2, 0].reshape(-1, M).copy(); lo_, hi_ = 12, len(g)-12
            m = g[lo_:hi_]; g[lo_:hi_] = .15*m+.85*m.mean(0)
            for _ in range(2): g = (np.roll(g, 1, 1)+2*g+np.roll(g, -1, 1))/4
            g[1:-1] = (g[:-2]+2*g[1:-1]+g[2:])/4
            a[:-2, :3] = g.reshape(-1, 1)
        a[:, :3] = a[:, :3]**1.3; a[:, 3] = 1; at.data.foreach_set('color', a.ravel())
    import json
    json.dump({n: [c if n == 'Pearl River' else min(1, c/ALB_MEAN) for c in lin(v)] for n, v in COLOURS.items()}, open(f'{OUT}/colours.json', 'w'))
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/raw.glb', export_image_format='JPEG', export_jpeg_quality=85,
                              export_yup=True, export_vertex_color='ACTIVE', export_apply=True)

# ---------- studio stills ----------
if A.views:
    bg, _ = principled('Studio', (.72, .71, .69), .9)
    prof = [(-9, 0)]+[(2.2+1.5*math.sin(t), 1.5-1.5*math.cos(t)) for t in np.linspace(0, math.pi/2, 16)]+[(3.7, 7)]
    vs = [(x, y, z) for y, z in prof for x in (-14, 14)]
    me = bpy.data.meshes.new('Cyc'); me.from_pydata(vs, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)])
    me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(bg)
    cyc = bpy.data.objects.new('Cyc', me); sc.collection.objects.link(cyc)
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = .35
    def area(loc, size, power, tgt=(0, 0, .4)):
        l = bpy.data.lights.new('A', 'AREA'); l.size = size; l.energy = power
        o = bpy.data.objects.new('A', l); o.location = loc
        o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        sc.collection.objects.link(o); return o
    k = WIDTH/3.6
    VIEWS = {'front': ((0, -7.5*k, 1.45), (0, 0, .40), 58), 'hero': ((-3.9*k, -5.6*k, 1.75), (0, 0, .36), 52),
             'side': ((-7.5, 0, 1.0), (0, 0, .42), 105), 'back': ((3.8*k, 5.6*k, 1.75), (0, 0, .36), 52),
             'top': ((0, -.01, 8.5*k), (0, 0, 0), 62), 'detail': ((-2.75*k, -2.3, 1.15), (-1.25*k, -.15, .42), 60),
             'match': ((0, -4.8, 1.28), (0, 0, 1.28), 47.6)}   # camera recovered from the 3 seater shop photo
    cam = bpy.data.cameras.new('C'); co = bpy.data.objects.new('C', cam); sc.collection.objects.link(co); sc.camera = co
    sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 24 if A.draft else 48; c.adaptive_threshold = .02
    c.use_denoising = True; c.use_adaptive_sampling = True; c.max_bounces = 5
    sc.view_settings.view_transform = 'Standard'
    sc.render.resolution_x, sc.render.resolution_y = (800, 500) if A.draft else (1600, 1000)
    lights = []
    for v in A.views.split(','):
        for o in lights: bpy.data.objects.remove(o)
        f = -1 if v == 'back' else 1; cyc.rotation_euler = (0, 0, {'back': math.pi, 'side': -math.pi/2}.get(v, 0))
        lights = [area((-3.5*f, -3.5*f, 4.2), 2.2, 265), area((4.5*f, -3*f, 2.6), 3, 72), area((0, 1.2*f, 4.5), 3, 88)]
        p, t, lens = VIEWS[v]; co.location = p; cam.lens = lens
        co.rotation_euler = (Vector(t)-Vector(p)).to_track_quat('-Z', 'Y').to_euler()
        cam.shift_y = -.276 if v == 'match' else 0
        if v == 'match': sc.render.resolution_x = sc.render.resolution_y = 800
        if v == 'top': co.rotation_euler = (0, 0, 0)
        sc.render.filepath = f'{OUT}/{v}.png'; bpy.ops.render.render(write_still=True); print('done', v)
