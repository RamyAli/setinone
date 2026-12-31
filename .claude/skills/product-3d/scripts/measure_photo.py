"""Recover the camera of a product photo and measure unknown heights from it.

Give points you can locate in the photo as X,Y,Z=u,v : X, Y, Z in cm (X from the product's centre, Y from its front face going back,
Z up from the floor) and u,v in pixels. Write ? for an unknown Z. Use at least 5 known points, at two or more depths.
  python measure_photo.py -- -130,0,0=80,490 130,0,0=720,490 -101,67,?=189,308 ..."""
import sys, numpy as np
pts = []
for a in [a for a in sys.argv[1:] if a != '--']:
    p, q = a.split('='); X, Y, Z = p.split(','); pts.append((float(X), float(Y), None if Z == '?' else float(Z), *map(float, q.split(','))))
unk = [i for i, p in enumerate(pts) if p[2] is None]; n = len(unk)
if 2*len(pts) < 5+n+1 or len({p[1] for p in pts if p[2] is not None}) < 2: sys.exit('Need more known points, at two or more depths.')
def res(t):
    f, cx, hy, D, e = np.exp(t[0]), t[1], t[2], np.exp(t[3]), t[4]; r = []
    for i, (X, Y, Z, u, v) in enumerate(pts):
        z = t[5+unk.index(i)] if Z is None else Z; r += [cx+f*X/(D+Y)-u, hy+f*(e-z)/(D+Y)-v]
    return np.array(r)
U = np.array([p[3:] for p in pts]); best = None
for D0 in (200, 400, 800):
    for e0 in (60, 120, 170):
        span = max(np.ptp([p[0] for p in pts]), 1); f0 = np.ptp(U[:, 0])/span*D0
        t = np.r_[np.log(f0), U[:, 0].mean(), U[:, 1].min(), np.log(D0), e0, [50.]*n]; lam = 1.
        for _ in range(400):
            r = res(t); J = np.stack([(res(t+h)-r)/1e-5 for h in np.eye(len(t))*1e-5], 1); A = J.T@J
            s = np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-9), -J.T@r)
            if (res(t+s)**2).sum() < (r**2).sum(): t = t+s; lam *= .4
            else: lam = min(lam*3, 1e9)
        c = (res(t)**2).mean()**.5
        if best is None or c < best[0]: best = (c, t)
c, t = best; print(f'average error {c:.1f} px (over about 4 px means a point is wrong)\ncamera distance {np.exp(t[3]):.0f} cm, eye height {t[4]:.0f} cm')
for i, k in enumerate(unk): print(f'point {k+1} height: {t[5+i]:.1f} cm')
