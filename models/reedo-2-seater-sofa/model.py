"""Reedo sofa: tufted seat between two padded arms, two separate adjustable backs standing on the seat, splayed metal legs.
Proportions measured from the front and back photos in the shop's dimension drawing."""
import math
def build(k, size):
    metal = k.material('Dark metal', (44, 40, 38), .38, .7)
    W, D, zb, inner, rs = .855, 1.05, .146, .615, .045
    # arms: flat piped outside, big round shoulder on the inside
    for s, n in ((-1, 'L'), (1, 'R')):
        c, h = s*(W+inner-.004)/2, (W-inner+.004)/2; out, ins = (.115, .012), (.045, .114)
        r4 = (out[0], out[1], ins[1], ins[0]) if s < 0 else (out[1], out[0], ins[0], ins[1])
        k.roll(f'Arm_{n}', [(c, 0), (c, D/2), (c, D)], h, zb, [(0, .575), (.10, .592), (.35, .600), (D-.1, .598), (D, .590)], ends=(rs, rs), radii=r4, puff=.008)
    # piping: along the outside top edge, down the front, round the corner and across the bottom
    e, o = .29*rs, .0035; side = [(W-e+o, y, .565) for y in (D-.06, .5, .05)]
    corner = [(W-.115+(.115-e+o)*math.cos(t), e-o, zb+.115-(.115-e+o)*math.sin(t)) for t in [math.pi/2*i/8 for i in range(9)]]
    half = [(W-e+o, e-o, .52)]+corner
    k.tube('Piping', [(-x, y, z) for x, y, z in side+half]+[(0, e-o, zb+e-o)]+(side+half)[::-1], .0042, bend=.03)
    # seat: four panels meeting at stitched seams, pressed in by buttons
    q = 2*inner/4
    for i in range(4):
        x0 = -inner+i*q; p = k.cushion(f'Seat_{i+1}', x0, x0+q, .004, D-.01, zb+.002, .452, (.03, .04, .07, .115), (.011, .011), puff=.011, bulge=0, div=40)
        seams = [x for x in (x0, x0+q) if abs(x) < inner-.05]
        k.dent(p, [(x, .0, .285) for x in seams], .050, .026, (0, 1, 0)); k.dent(p, [(x, y, .455) for x in seams for y in (.27, .56)], .055, .026)
    k.cushion('Seat_rear', -q, q, .905, D-.005, zb+.002, .456, (.03, .03, .07, .03), (.011, .011), puff=.011, bulge=0, div=20)   # the rear middle is one wide panel
    # backs: a tufted cushion in front of a slimmer upholstered panel, both leaning back a little
    for s, n in ((-1, 'L'), (1, 'R')):
        c = s*.3035; b = k.cushion(f'Back_{n}', c-.300, c+.300, .745, .900, .448, .905, (.05, .04, .055, .06), (.055, .055), puff=.022, bulge=.006, crease=.001, div=40)
        k.dent(b, [((c-.27, .735, .690), (c+.27, .735, .690))], .012, .007, (0, 1, 0)); k.dent(b, [(c, .725, .690)], .060, .034, (0, 1, 0)); k.dent(b, [(c, .72, .74), (c, .72, .64)], .03, .006, (0, 1, 0)); k.tilt(b, .82, .45, 7)
        p = k.cushion(f'Back_panel_{n}', c-.272, c+.272, .892, .968, .476, .815, (.02, .03, .03, .02), (.03, .03), puff=.007, bulge=.003, div=20); k.tilt(p, .82, .45, 7)
        k.block(f'Hinge_{n}', c-.03, c+.03, .895, .955, .440, .492, r=.004, mat=metal)
    for sx, a in ((-1, 'L'), (1, 'R')):
        for y0, y1, b in ((.055, .115, 'front'), (D-.055, D-.115, 'back')):
            k.cylinder(f'Leg_{a}_{b}', sx*.796, y0, 0, .140, .011, .026, metal, seg=4, top=(sx*.735, y1))
            x0, x1 = sorted((sx*.755, sx*.640)); k.block(f'Leg_plate_{a}_{b}', x0, x1, y1-.024, y1+.024, .134, .150, r=.004, mat=metal)
