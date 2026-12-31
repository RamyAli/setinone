"""Modelling kit for product-3d. A product's model.py defines build(k, size) and adds parts with this kit.

Units are metres, Z up, floor at z=0, product front faces -Y. x runs -W/2..W/2 and y runs 0 (front)..D (back).
The pipeline scales the result to the exact listed size, so small overshoots are fine."""
import math
import bpy, bmesh
import numpy as np
from mathutils import Vector, noise

TILE = .25                                            # one texture repeat in metres; surface_maps sets 1 m for wood
lin = lambda c: tuple(((v/255+.055)/1.055)**2.4 if v > 10 else v/255/12.92 for v in c)
def slug(n): return '-'.join(''.join(ch if ch.isalnum() else ' ' for ch in n.lower()).split())

def tile_noise(rng, n, cx, cy=None):
    """Tileable smooth noise, roughly -1..1. Higher cut = finer detail; different cx, cy = streaks."""
    f = np.fft.fftfreq(n)*n; X, Y = np.meshgrid(f, f)
    a = np.fft.ifft2(np.fft.fft2(rng.standard_normal((n, n)))*np.exp(-(X/cx)**2-(Y/(cy or cx))**2)).real
    return a/a.std()/2

def surface_maps(kind, n=1024):
    """(greyscale albedo, normal map) for the main material: weave, wood, or plain."""
    global TILE; TILE = 1. if kind == 'wood' else .25
    rng = np.random.default_rng(7); tn = lambda *c: tile_noise(rng, n, *c)
    if kind == 'weave':
        T = 64; y, x = np.mgrid[0:n, 0:n]/n*T
        x = x+.30*tn(24)+.10*tn(90); y = y+.30*tn(24)+.10*tn(90)
        ix, iy = np.floor(x).astype(int) % T, np.floor(y).astype(int) % T; fx, fy = x % 1, y % 1
        up = (ix+iy) % 2 == 0; across, along = np.where(up, fx, fy), np.where(up, fy, fx)
        h = np.sqrt(np.clip(1-(2*across-1)**2, 0, 1))*(.45+.55*np.sin(np.pi*along))+.10*tn(200)
        cell = rng.normal(0, 1, (T, T))[iy, ix]; warp, weft = rng.normal(0, 1, T)[ix], rng.normal(0, 1, T)[iy]
        alb = .80+.15*(h-.6)+.055*cell+.010*np.where(up, warp, weft)+.03*tn(200); k = 5.
    elif kind == 'wood':                              # grain runs along U
        h = .5*tn(2, 90)+.35*tn(5, 260)+.15*tn(14, 480); alb = .78+.055*tn(1.5, 9)+.05*tn(2, 45)+.06*h; k = .8
    else: h = .5*tn(120); alb = np.full((n, n), .8); k = .5
    dx = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*k/2; dy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*k/2
    nz = 1/np.sqrt(dx*dx+dy*dy+1)
    return np.clip(alb, .3, 1), np.stack([-dx*nz*.5+.5, -dy*nz*.5+.5, nz*.5+.5], -1)

class Kit:
    def __init__(self, main): self.main = main; self.parts = []; self.mats = {}; self.seed = 0

    def material(self, name, rgb, rough=.4, metal=0.):
        """A fixed secondary material (legs, metal, glass-look, stone). rgb is sRGB 0-255."""
        if name not in self.mats:
            m = bpy.data.materials.new(name); m.use_nodes = True
            b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
            b.inputs['Base Color'].default_value = (*lin(rgb), 1); b.inputs['Roughness'].default_value = rough
            b.inputs['Metallic'].default_value = metal; self.mats[name] = m
        return self.mats[name]

    def add(self, ob, mat=None, uv=True):
        """Register any Blender mesh object. mat=None uses the main (colour-changing) material."""
        bpy.context.view_layer.update(); me = ob.data; me.transform(ob.matrix_world); ob.matrix_world.identity()
        me.materials.clear(); me.materials.append(mat or self.main)
        if uv:                                        # box projection at real-world scale, grain along the longest side
            while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
            L = me.uv_layers.new(name='UVMap').data; P = np.array([v.co for v in me.vertices]); ln = int(np.argmax(P.max(0)-P.min(0)))
            for p in me.polygons:
                a = int(np.argmax(np.abs(p.normal))); ax = [i for i in range(3) if i != a]
                if ln in ax: ax = [ln]+[i for i in ax if i != ln]
                for li in p.loop_indices:
                    co = me.vertices[me.loops[li].vertex_index].co; L[li].uv = (co[ax[0]]/TILE+self.seed*.37, co[ax[1]]/TILE+self.seed*.21)
        self.seed += 1; self.parts.append(ob); return ob

    def block(self, name, x0, x1, y0, y1, z0, z1, r=.004, mat=None, seg=4):
        """Hard box with rounded edges: table tops, frames, panels, drawers."""
        me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts: v.co = ((x0+x1)/2+v.co.x*(x1-x0), (y0+y1)/2+v.co.y*(y1-y0), (z0+z1)/2+v.co.z*(z1-z0))
        r = min(r, .49*min(x1-x0, y1-y0, z1-z0))
        if r > 0: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=r, segments=seg, profile=.5, affect='EDGES')
        bm.to_mesh(me); bm.free(); return self._link(name, me, mat)

    def cylinder(self, name, x, y, z0, z1, r0, r1=None, mat=None, seg=48, top=None):
        """Upright round part, radius r0 at z0 and r1 at z1. top=(x, y) leans it, for splayed legs."""
        r1 = r0 if r1 is None else r1; tx, ty = top or (x, y); e = min(.003, r0/4, r1/4)
        prof = [(z0, 0), (z0, r0-e), (z0+e, r0), (z1-e, r1), (z1, r1-e), (z1, 0)]
        return self.lathe(name, [(r, z) for z, r in prof], x, y, mat, seg, (tx-x, ty-y))

    def lathe(self, name, profile, x=0, y=0, mat=None, seg=64, lean=(0, 0)):
        """Spin a (radius, z) profile, listed bottom to top, round a vertical axis: vases, lamps, pedestals."""
        z0, z1 = profile[0][1], profile[-1][1]; V, F = [], []; n = len(profile)
        for r, z in profile:
            t = (z-z0)/max(z1-z0, 1e-6)
            V += [(x+lean[0]*t+max(r, 1e-5)*math.cos(a), y+lean[1]*t+max(r, 1e-5)*math.sin(a), z) for a in np.linspace(0, 2*math.pi, seg, endpoint=False)]
        for i in range(n-1):
            for j in range(seg): q = (j+1) % seg; F.append((i*seg+j, i*seg+q, (i+1)*seg+q, (i+1)*seg+j))
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=5e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        return self._link(name, me, mat)

    def _link(self, name, me, mat):
        ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
        bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob
        bpy.ops.object.shade_smooth_by_angle(angle=.7); return self.add(ob, mat)

    def cushion(self, name, x0, x1, y0, y1, z0, z1, radii=(.03, .03, .08, .08), ends=(.05, .05), puff=.008, bulge=.004, crease=.0025, mat=None):
        """Upholstered block: a side profile swept along X. radii = front-bottom, back-bottom, back-top, front-top
        corner radii; ends = rounding at the x0 and x1 ends; puff = how much the faces swell."""
        A = 10; M = 4*(A+1)+36; rl, rr = ends; self.seed += 1; seed = self.seed
        def loop(d=0.):
            a0, a1, b0, b1 = y0+d, y1-d, z0+d, z1-d; pts = []; arcs = []
            for (cy, cz, sy, sz, g), r in zip([(a0, b0, 1, 1, 180), (a1, b0, -1, 1, 270), (a1, b1, -1, -1, 0), (a0, b1, 1, -1, 90)], radii):
                r = max(r-d, .002); arcs.append([(cy+sy*r+r*math.cos(math.radians(g+90*i/A)), cz+sz*r+r*math.sin(math.radians(g+90*i/A))) for i in range(A+1)])
            for q in range(4):
                pts += arcs[q]; a, b = np.array(arcs[q][-1]), np.array(arcs[(q+1) % 4][0]); pts += [tuple(a+(b-a)*i/10) for i in range(1, 10)]
            return np.array(pts)
        base = loop(); cen = np.array([(y0+y1)/2, (z0+z1)/2])
        arc = np.r_[0, np.cumsum(np.linalg.norm(np.roll(base, -1, 0)-base, axis=1))]; rings = []
        for f in (.25, .5, .75, .93): rings.append((x0-bulge*(1-f*f), cen+(loop(rl)-cen)*f))
        st = [math.radians(a) for a in (0, 6, 14, 28, 42, 56, 70, 82)]
        body = [(x0+rl-rl*math.cos(t), rl-rl*math.sin(t)) for t in st]+[(x, 0) for x in np.linspace(x0+rl, x1-rr, 22)]+[(x1-rr+rr*math.cos(t), rr-rr*math.sin(t)) for t in st][::-1]
        for q, (x, d) in enumerate(body):
            p = loop(d); t = (x-x0)/(x1-x0); s = puff*(1-(2*t-1)**4)-(crease if q in (1, len(body)-2) else 0)
            nr = np.roll(p, -1, 0)-np.roll(p, 1, 0); nr = np.stack([nr[:, 1], -nr[:, 0]], 1); nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-9)
            rings.append((x, p+nr*s*np.where(p[:, 1] < z0+.02, 0, 1)[:, None]))
        for f in (.93, .75, .5, .25): rings.append((x1+bulge*(1-f*f), cen+(loop(rr)-cen)*f))
        V = [(x, *q) for x, p in rings for q in p]; R = len(rings); V += [(x0-bulge, *cen), (x1+bulge, *cen)]; cl, cr = R*M, R*M+1
        bx = np.array(body); ul = np.r_[0, np.cumsum(np.hypot(*np.diff(bx, axis=0).T))]; off = Vector((seed*3.7, seed*1.3, 0)); W = []
        for v in V:                                   # soft, irregular upholstery
            v = Vector(v); W.append(v+(noise.noise_vector(v*4.5+off)*.0035+noise.noise_vector(v*11+off)*.0011)*min(1, max(0, (v.z-z0)/.08)))
        F, UV = [], []; flat = lambda q: [(V[a][1]/TILE, V[a][2]/TILE) for a in q]
        for i in range(R-1):
            for j in range(M):
                q = (i*M+j, i*M+(j+1) % M, (i+1)*M+(j+1) % M, (i+1)*M+j); F.append(q)
                if i < 4 or i >= R-5: UV += flat(q)
                else:
                    xa, xb = (ul[min(max(g-4, 0), len(ul)-1)]/TILE+seed*.37 for g in (i, i+1))
                    UV += [(xa, arc[j]/TILE), (xa, arc[j+1]/TILE), (xb, arc[j+1]/TILE), (xb, arc[j]/TILE)]
        for j in range(M):
            for q in ((cl, (j+1) % M, j), (cr, (R-1)*M+j, (R-1)*M+(j+1) % M)): F.append(q); UV += flat(q)
        me = bpy.data.meshes.new(name); me.from_pydata(W, [], F); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(UV, 'f4').ravel())
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); ob['loop'] = M
        return self.add(ob, mat, uv=False)
