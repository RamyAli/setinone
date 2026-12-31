"""Neospace sofa: one padded roll runs from arm to arm round the back, with a wood inlay in each arm front.
Proportions measured from the shop's cut-out front photo."""
import math
def build(k, size):
    wood = k.material('Wood', (106, 59, 35), .4); dark = k.material('Base', (22, 21, 21), .7)
    cx, r, by = .800, .30, .862                       # arm centre line, corner radius, back centre line
    def path(s):                                      # left (s=-1) or right arm, front to back, then to the middle
        p = [(s*cx, .012), (s*cx, by-r)]+[(s*(cx-r+r*math.cos(t)), by-r+r*math.sin(t)) for t in [math.pi/2*i/16 for i in range(1, 17)]]+[(0, by)]
        return p
    arm, corner = by-r-.012, r*math.pi/2; end = arm+corner+cx-r
    half = [(0, .130), (.30, .132), (arm+corner, .128), (end, .122)]
    top = [(0, .565), (.10, .588), (.30, .640), (.62, .722), (arm+corner, .765), (end, .770)]
    bot = [(0, .032), (arm, .032), (arm+corner, .09), (end, .10)]
    cuts = [(0, .305), (.307, arm+corner-.05), (arm+corner-.048, end-.001)]
    for s, n in ((-1, 'L'), (1, 'R')):
        k.roll(f'Arm_{n}', path(s), half, bot, top, .125, .075, (.095, .028), cuts[0], slot=dict(width=.030, depth=.070, z0=.12, z1=.47))
        k.roll(f'Corner_{n}', path(s), half, bot, top, .122, .06, (.028, .028), cuts[1])
        k.roll(f'Back_{n}', path(s), half, bot, top, .118, .05, (.028, .024), cuts[2])
        x = s*cx; k.block(f'Inlay_{n}', x-.021, x+.021, .030, .075, .125, .468, r=.012, mat=wood)
        k.cylinder(f'Foot_{n}_front', x, .10, 0, .045, .030, .038, wood); k.cylinder(f'Foot_{n}_back', s*.62, .80, 0, .11, .024, .028, dark)
    k.cushion('Seat', -.688, .688, .055, .80, .145, .440, (.05, .03, .04, .135), (.06, .06), puff=.018, bulge=.002)
    k.cylinder('Leg_middle', 0, .13, 0, .16, .017, mat=dark); k.block('Base', -.64, .64, .16, .84, .10, .16, r=.01, mat=dark)
