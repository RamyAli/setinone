"""Cove Lounge Chair: thick rounded arms and back of equal height, plump seat, bronze tube round each arm.
Proportions measured from the shop's front and side photos."""
def build(k, size):
    W, D, H = size['w']/100, size['d']/100, size['h']/100
    bronze = k.material('Bronze', (112, 69, 43), .28, .95); dark = k.material('Base', (26, 25, 25), .8)
    t = .010; out = W/2-2*t+.002; arm = .172; inner = out-arm; top = H-.012
    for s, n in ((-1, 'L'), (1, 'R')):
        x0, x1 = sorted((s*out, s*(inner-.006)))
        k.cushion(f'Arm_{n}', x0, x1, .012, D-.012, .008, top, (.075, .075, .085, .085), (.070, .070), puff=.012, bulge=.004)
        x = s*(W/2-t); y0, y1, z = .155, D-.075, .585
        k.tube(f'Frame_{n}', [(s*.36, y0+.03, t), (x, y0+.005, t), (x, y0, z), (x, y1, z), (x, y1-.005, t), (s*.36, y1-.03, t)], t, bend=.045, mat=bronze)
    k.cushion('Back', -inner-.012, inner+.012, D-.235, D-.004, .06, top+.008, (.03, .05, .085, .095), (.045, .045), puff=.016, bulge=.002)
    k.cushion('Seat', -inner-.006, inner+.006, .022, D-.20, .058, .425, (.095, .02, .04, .165), (.085, .085), puff=.020, bulge=.002)
    k.pillow('Cushion', (0, D-.285, .515), (1, 0, 0), (0, .30, 1), inner-.012, .108, (.085, .06), fill=(7, 2.6), ear=.02, wrinkle=.005, n=(64, 28))
    k.block('Base', -inner+.03, inner-.03, .10, D-.10, .025, .075, r=.01, mat=dark)
