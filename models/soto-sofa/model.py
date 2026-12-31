"""Soto Sofa: rounded modular sofa. Proportions measured from the shop photos."""
def build(k, size):
    W, D, H, N = size['w']/100, size['d']/100, size['h']/100, size['seats']
    arm_w, arm_h, seat_h, leg, back = .29, .53, .43, .05, .33
    legs = k.material('Leg', (28, 28, 29), .38); hw = W/2; inner = hw-arm_w; sw = 2*inner/N
    k.cushion('Arm_L', -hw, -inner, 0, D, leg, arm_h, (.03, .03, .11, .10), (.065, .045), puff=.006)
    k.cushion('Arm_R', inner, hw, 0, D, leg, arm_h, (.03, .03, .11, .10), (.045, .065), puff=.006)
    for i in range(N):
        x = -inner+i*sw
        k.cushion(f'Seat_{i+1}', x+.001, x+sw-.001, .005, D-back+.05, leg, seat_h-.012, (.02, .02, .03, .115), (.028, .028), puff=.014, bulge=.001)
        k.cushion(f'Back_{i+1}', x+.001, x+sw-.001, D-back, D-.004, leg, H-.010, (.02, .03, .12, .17), (.05, .05), puff=.010, bulge=.001)
    xs = [-hw+.075, hw-.075]
    for i in range(1, N): xs += [-inner+i*sw-.045, -inner+i*sw+.045]
    for n, x in enumerate(xs):
        for y in (.075, D-.075): k.cylinder(f'Leg_{n+1}_{"F" if y < .5 else "B"}', x, y, 0, leg+.01, .024, .028, legs, seg=32)
