"""Dune Harmony Sofa: soft asymmetric sofa. Quilted fabric on the left seat and arm, tan leather on the rest.
Positions measured from the shop's front photo (cm from the centre line)."""
def build(k, size):
    tan = k.material('Leather', (141, 121, 101), .5); foot = k.material('Foot', (24, 24, 25), .5)
    fl = .03; X, Y = (1, 0, 0), (0, 1, 0)
    # seats: seam plane at about 19 cm, crown at about 39 cm
    k.pillow('Seat_quilted', (-.83, .455, .19), X, Y, .475, .455, (.195, .19), fill=(8, 6), ear=.02, floor=fl, n=(150, 48),
             channels=dict(count=9, depth=.016, width=.010, start=-.8, end=.15))
    k.pillow('Seat_leather', (.555, .455, .195), X, Y, .925, .46, (.215, .19), fill=(8, 6), ear=.018, floor=fl, n=(96, 48), wrinkle=.006, mat=tan)
    # backs lean back slightly, corners pointed
    lean = (0, .10, 1)
    k.pillow('Back_low', (-.515, .86, .385), X, lean, .965, .335, (.135, .10), fill=(12, 4), ear=.012, floor=fl, tuck=.10, n=(96, 40), wrinkle=.005, mat=tan)
    k.pillow('Back_tall', (.92, .85, .49), X, lean, .51, .445, (.155, .105), fill=(6, 4), ear=.03, floor=fl, tuck=.10, n=(64, 52), wrinkle=.007, mat=tan)
    # arms: upright cushions leaning outwards
    k.pillow('Arm_quilted', (-1.34, .455, .30), Y, (-.12, 0, 1), .465, .275, (.15, .155), fill=(3.8, 3.2), ear=.035, floor=fl, tuck=.16, n=(110, 40),
             channels=dict(count=8, depth=.010, width=.010, start=.9, end=.1))
    k.pillow('Arm_leather', (1.35, .60, .30), Y, (.12, 0, 1), .36, .275, (.15, .14), fill=(3.8, 3.2), ear=.035, floor=fl, tuck=.16, n=(64, 40), mat=tan)
    for i, x in enumerate((-1.2, -.45, .5, 1.2)):
        for y in (.24, .84): k.block(f'Foot_{i+1}_{"F" if y < .5 else "B"}', x-.05, x+.05, y-.05, y+.05, 0, .06, r=.006, mat=foot)
