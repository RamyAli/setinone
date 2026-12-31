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

def leather_grain(n=1024, cells=84):
    """Tileable pebbled leather as a normal map: small soft cells with fine creases between them."""
    rng = np.random.default_rng(11); J = rng.random((cells, cells, 2)); y, x = np.mgrid[0:n, 0:n]/n*cells
    x = x+.35*tile_noise(rng, n, 30); y = y+.35*tile_noise(rng, n, 30); ix, iy = np.floor(x).astype(int), np.floor(y).astype(int)
    d = np.sort(np.stack([np.hypot(ix+a+J[(iy+b) % cells, (ix+a) % cells, 0]-x, iy+b+J[(iy+b) % cells, (ix+a) % cells, 1]-y) for a in (-1, 0, 1) for b in (-1, 0, 1)]), 0)
    h = np.clip((d[1]-d[0])*2.2, 0, 1)**.6+.12*tile_noise(rng, n, 220); k = 3.
    dx = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*k/2; dy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*k/2; nz = 1/np.sqrt(dx*dx+dy*dy+1)
    return np.stack([-dx*nz*.5+.5, -dy*nz*.5+.5, nz*.5+.5], -1)

class Kit:
    def __init__(self, main, save=None): self.main = main; self.save = save; self.parts = []; self.mats = {}; self.seed = 0

    def material(self, name, rgb, rough=.4, metal=0.):
        """A fixed secondary material (legs, metal, glass-look, stone). rgb is sRGB 0-255."""
        if name not in self.mats:
            m = bpy.data.materials.new(name); m.use_nodes = True
            b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
            b.inputs['Base Color'].default_value = (*lin(rgb), 1); b.inputs['Roughness'].default_value = rough
            b.inputs['Metallic'].default_value = metal; self.mats[name] = m
        return self.mats[name]

    def leather(self, name, rgb, rough=.5, grain=.45):
        """Leather with a visible grain, as a second material beside the main cloth."""
        if name in self.mats: return self.mats[name]
        m = self.material(name, rgb, rough); N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
        t, nm = N.new('ShaderNodeTexImage'), N.new('ShaderNodeNormalMap'); t.image = self.save('leather-normal', leather_grain()); nm.inputs[0].default_value = grain
        L.new(t.outputs[0], nm.inputs[1]); L.new(nm.outputs[0], b.inputs['Normal']); return m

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

    def roll(self, name, path, a, z0, z1, rtop=.12, rbot=.06, ends=(.03, .03), span=None, puff=.010, slot=None, radii=None, mat=None):
        """Padded roll that follows a path seen from above: arms that curve into a back, tub chairs, curved sofas.
        path: (x, y) points along the centre line; a: half width, z0/z1: bottom/top. Each of these is one number or a list of
        (distance along the path, value). span: (from, to) distances, to cut one roll into panels that meet at a seam.
        radii: four corner radii instead of rtop/rbot: bottom-left, bottom-right, top-right, top-left, looking along the path.
        slot: dict(width, depth, z0, z1) presses a vertical groove into the start end, for a wood or metal inlay."""
        self.seed += 1; seed = self.seed; pa = np.array(path, float); cum = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pa, axis=0), axis=1))]; A = 10; M = 4*(A+1)+4*13
        val = lambda q, t: float(q) if np.isscalar(q) else float(np.interp(t, *zip(*q))); at = lambda t: np.array([np.interp(t, cum, pa[:, i]) for i in (0, 1)])
        s0, s1 = span or (0, cum[-1]); rs, re = ends
        def ring(t, d, f=1., lift=0.):
            t_ = min(max(t, 0), cum[-1]); h = (at(min(t_+.02, cum[-1]))-at(max(t_-.02, 0))); h /= np.linalg.norm(h); c = at(t_)+h*(t-t_); n = np.array([h[1], -h[0]]); w, b0, b1 = val(a, t_), val(z0, t_), val(z1, t_)
            u0, u1, v0, v1 = -w+d, w-d, b0+d, b1-d; pts, arcs = [], []
            for (cu, cz, su, sz, g), r in zip([(u0, v0, 1, 1, 180), (u1, v0, -1, 1, 270), (u1, v1, -1, -1, 0), (u0, v1, 1, -1, 90)], radii or (rbot, rbot, rtop, rtop)):
                r = max(min(r, w-.004)-d, .002); arcs.append([(cu+su*r+r*math.cos(math.radians(g+90*i/A)), cz+sz*r+r*math.sin(math.radians(g+90*i/A))) for i in range(A+1)])
            for q in range(4): p, q2 = np.array(arcs[q][-1]), np.array(arcs[(q+1) % 4][0]); pts += arcs[q]+[tuple(p+(q2-p)*i/14) for i in range(1, 14)]
            pts = np.array(pts); m = np.array([0, (v0+v1)/2]); nr = np.roll(pts, -1, 0)-np.roll(pts, 1, 0); nr = np.stack([nr[:, 1], -nr[:, 0]], 1); nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-9)
            pts = m+(pts+nr*lift*np.where(pts[:, 1] < v0+.02, 0, 1)[:, None]-m)*f; return np.c_[c[0]+n[0]*pts[:, 0], c[1]+n[1]*pts[:, 0], pts[:, 1]], pts, h
        fs = np.linspace(.05, .95, 15); st = [math.radians(x) for x in (0, 7, 16, 28, 42, 56, 70, 82)]; R = []
        for f in fs: R.append((*ring(s0, rs, f), 0, True))
        body = [(s0+rs-rs*math.cos(t), rs-rs*math.sin(t)) for t in st]+[(t, 0) for t in np.linspace(s0+rs, s1-re, max(8, int((s1-s0)/.028)))]+[(s1-re+re*math.cos(t), re-re*math.sin(t)) for t in st][::-1]
        for t, d in body: q = (t-s0)/(s1-s0); R.append((*ring(t, d, 1, puff*(1-(2*q-1)**4)), t, False))
        for f in fs[::-1]: R.append((*ring(s1, re, f), s1, True))
        off = Vector((seed*2.3, seed*1.7, 0)); V, F, UV = [], [], []
        for i, (P, uz, h, t, cap) in enumerate(R):
            if slot and i < len(fs)+9:                # push the start end inwards along the groove, deepest in the middle
                k = slot['depth']*np.exp(-(uz[:, 0]/slot['width'])**2)*np.clip((uz[:, 1]-slot['z0']+.03)/.05, .28, 1)*np.clip((slot['z1']+.03-uz[:, 1])/.05, 0, 1); P = P+np.c_[np.outer(k, h), np.zeros(len(k))]
            for p in P: v = Vector(p); V.append(v+(noise.noise_vector(v*4.5+off)*.0035+noise.noise_vector(v*11+off)*.0010)*min(1, max(0, (v.z-.03)/.08)))
        L = np.r_[0, np.cumsum(np.linalg.norm(np.roll(R[len(R)//2][1], -1, 0)-R[len(R)//2][1], axis=1))]; n = len(R); side = [np.hypot(0, 0)]
        for (P, *_), (Q, *_) in zip(R, R[1:]): side.append(side[-1]+float(np.median(np.linalg.norm(Q-P, axis=1))))
        for i in range(n-1):
            cap = R[i][4] and R[i+1][4]
            for j in range(M):
                j2 = (j+1) % M; F.append((i*M+j, i*M+j2, (i+1)*M+j2, (i+1)*M+j))
                UV += [tuple(R[x][1][y]/TILE) for x, y in ((i, j), (i, j2), (i+1, j2), (i+1, j))] if cap else [(side[i]/TILE+seed*.37, L[j]/TILE), (side[i]/TILE+seed*.37, L[j+1]/TILE), (side[i+1]/TILE+seed*.37, L[j+1]/TILE), (side[i+1]/TILE+seed*.37, L[j]/TILE)]
        for i, rev in ((0, 1), (n-1, 0)): q = [i*M+j for j in range(M)]; q = q[::-1] if rev else q; F.append(q); UV += [tuple(R[i][1][x % M]/TILE) for x in q]
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(UV, 'f4').ravel()); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return self.add(ob, mat, uv=False)

    def tube(self, name, pts, r, bend=.04, mat=None, seg=14):
        """Bent metal tube through pts, with rounded corners of radius bend: frames, handles, sled legs."""
        pts = [np.array(p, float) for p in pts]; path = [pts[0]]
        for a, b, c in zip(pts, pts[1:], pts[2:]):
            u, v = (a-b)/np.linalg.norm(a-b), (c-b)/np.linalg.norm(c-b); half = math.acos(np.clip(u@v, -1, 1))/2; t = min(bend/math.tan(half), .49*np.linalg.norm(a-b), .49*np.linalg.norm(c-b))
            path += [(1-s)**2*(b+u*t)+2*s*(1-s)*(b*.62+(b+(u+v)*t/2)*.38)+s*s*(b+v*t) for s in np.linspace(0, 1, 9)]
        path = np.array(path+[pts[-1]]); path = path[np.r_[True, np.linalg.norm(np.diff(path, axis=0), axis=1) > 1e-5]]; T = np.gradient(path, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.cross(T[0], [0, 0, 1.] if abs(T[0][2]) < .9 else [1., 0, 0]); V, F = [], []
        for p, t in zip(path, T):
            N = N-(N@t)*t; N /= np.linalg.norm(N); B = np.cross(t, N); V += [tuple(p+r*(math.cos(a)*N+math.sin(a)*B)) for a in np.linspace(0, 2*math.pi, seg, endpoint=False)]
        n = len(path)
        for i in range(n-1):
            for j in range(seg): q = (j+1) % seg; F.append((i*seg+j, i*seg+q, (i+1)*seg+q, (i+1)*seg+j))
        F += [tuple(range(seg))[::-1], tuple((n-1)*seg+j for j in range(seg))]; me = bpy.data.meshes.new(name); me.from_pydata(V, [], F)
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); ob = self._link(name, me, mat); ob['path'] = [float(x) for x in path.ravel()]; return ob

    def _link(self, name, me, mat):
        ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
        bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob
        bpy.ops.object.shade_smooth_by_angle(angle=.7); return self.add(ob, mat)

    def cushion(self, name, x0, x1, y0, y1, z0, z1, radii=(.03, .03, .08, .08), ends=(.05, .05), puff=.008, bulge=.004, crease=.0025, div=10, mat=None):
        """Upholstered block: a side profile swept along X. radii = front-bottom, back-bottom, back-top, front-top
        corner radii; ends = rounding at the x0 and x1 ends; puff = how much the faces swell;
        div = points along each straight side, raise to about 40 before using dent()."""
        A = 10; M = 4*(A+1)+4*(div-1); rl, rr = ends; self.seed += 1; seed = self.seed
        def loop(d=0.):
            a0, a1, b0, b1 = y0+d, y1-d, z0+d, z1-d; pts = []; arcs = []
            for (cy, cz, sy, sz, g), r in zip([(a0, b0, 1, 1, 180), (a1, b0, -1, 1, 270), (a1, b1, -1, -1, 0), (a0, b1, 1, -1, 90)], radii):
                r = max(r-d, .002); arcs.append([(cy+sy*r+r*math.cos(math.radians(g+90*i/A)), cz+sz*r+r*math.sin(math.radians(g+90*i/A))) for i in range(A+1)])
            for q in range(4):
                pts += arcs[q]; a, b = np.array(arcs[q][-1]), np.array(arcs[(q+1) % 4][0]); pts += [tuple(a+(b-a)*i/div) for i in range(1, div)]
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

    def dent(self, ob, marks, radius=.05, depth=.02, direction=(0, 0, -1)):
        """Press buttons and stitched lines into a finished part. marks: points (x, y, z), or pairs of points for a line."""
        d = np.array(direction, float); d /= np.linalg.norm(d); me = ob.data; P = np.array([v.co for v in me.vertices]); h = np.zeros(len(P))
        for m in marks:
            a, b = (np.array(m[0], float), np.array(m[1], float)) if np.ndim(m) == 2 else (np.array(m, float),)*2; ab = b-a
            t = np.clip((P-a)@ab/max(ab@ab, 1e-12), 0, 1); h = np.maximum(h, np.exp(-(np.linalg.norm(P-a-t[:, None]*ab, axis=1)/radius)**2))
        me.vertices.foreach_set('co', (P+np.outer(h*depth, d)).astype('f4').ravel()); me.update(); return ob

    def tilt(self, ob, y, z, degrees):
        """Lean a finished part backwards round the line at (y, z), for reclined backs."""
        a = math.radians(degrees); me = ob.data
        for v in me.vertices: dy, dz = v.co.y-y, v.co.z-z; v.co.y, v.co.z = y+dy*math.cos(a)+dz*math.sin(a), z+dz*math.cos(a)-dy*math.sin(a)
        me.update(); return ob

    def pillow(self, name, c, U, V, a, b, t, fill=(4, 4), ear=.03, channels=None, wrinkle=.004, floor=None, tuck=0., n=(72, 44), mat=None):
        """Soft two-sided cushion with a seam all round and pointed corners. c: centre; U, V: directions of its long and short
        side; a, b: half sizes along them; t: (front, back) thickness each side of the seam plane, front being U x V;
        fill: higher is boxier; tuck: rounds the two corners at the V- end inwards, for upright cushions; ear: how far the edges pull in between corners; floor: flatten below this height;
        channels: dict(count, depth, width, start, end) of stitched lines along V, full at v=start and gone at v=end (-1..1)."""
        self.seed += 1; seed = self.seed; c = np.array(c, float); U = np.array(U, float); V = np.array(V, float)
        U /= np.linalg.norm(U); V /= np.linalg.norm(V); Nn = np.cross(U, V); nu, nv = n
        su, sv = np.linspace(-1, 1, nu+1), np.linspace(-1, 1, nv+1); u, v = np.meshgrid(np.sin(su*np.pi/2), np.sin(sv*np.pi/2), indexing='ij')
        if channels: u = np.meshgrid(.35*np.sin(su*np.pi/2)+.65*su, sv, indexing='ij')[0]     # even columns, so every line is resolved
        X, Y = a*u*(1-ear*(1-v*v)*u*u), b*v*(1-ear*(1-u*u)*v*v); base = np.sqrt(np.clip(1-np.abs(u)**fill[0], 0, 1)*np.clip(1-np.abs(v)**fill[1], 0, 1))
        X = X*(1-tuck*np.clip(-v, 0, 1)**4*u*u)
        P, F, UV = [], [], []; off = Vector((seed*2.7, seed*1.9, 0))
        for side, th in ((1, t[0]), (-1, t[1])):
            h = th*base
            for cu in (-1, 1):                        # gathers running into each corner
                for cv in (-1, 1):
                    r = np.hypot((u-cu)*a, (v-cv)*b)/min(a, b); g = np.arctan2((v-cv)*b*-cv, (u-cu)*a*-cu); h = h+wrinkle*np.exp(-(r/.55)**2)*np.sin(g*15+seed)*np.minimum(1, r*3)*(base > 0)
            if channels:
                ch = channels; m = np.clip((v-ch['end'])/(ch['start']-ch['end']), 0, 1); m = m*m*(3-2*m)
                for q in np.linspace(-1, 1, ch['count']+2)[1:-1]: h = h-ch['depth']*m*np.exp(-((u-q*.94)*a/ch['width'])**2)*np.minimum(1, base*2.5)
            Q = c+X[..., None]*U+Y[..., None]*V+side*h[..., None]*Nn; o = len(P)
            for i in range(nu+1):
                for j in range(nv+1):
                    p = Vector(Q[i, j]); k = min(1., float(base[i, j])*1.6); p += (noise.noise_vector(p*4+off)*.006+noise.noise_vector(p*10+off)*.0018)*k
                    if floor is not None and p.z < floor+.03: p.z = floor+.03*math.exp((p.z-floor-.03)/.03)     # sits flat and soft on its base
                    P.append(p)
            lu = np.r_[0, np.cumsum(np.hypot(np.diff(X[:, nv//2]), np.diff(h[:, nv//2])))]; lv = np.r_[0, np.cumsum(np.hypot(np.diff(Y[nu//2]), np.diff(h[nu//2])))]
            for i in range(nu):
                for j in range(nv):
                    q = [(i, j), (i+1, j), (i+1, j+1), (i, j+1)]; q = q if side > 0 else q[::-1]
                    F.append([o+x*(nv+1)+y for x, y in q]); UV += [(lu[x]/TILE+seed*.37, lv[y]/TILE+(side < 0)*.5) for x, y in q]
        me = bpy.data.meshes.new(name); me.from_pydata(P, [], F); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(UV, 'f4').ravel())
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-4); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return self.add(ob, mat, uv=False)
