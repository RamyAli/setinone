import sys
sys.path.insert(0, '/tmp/claude-0/s/893947392972/scratchpad/userflow')
import flowkit as K
import build_pdpflow as P
html = K.render({'mod': P, 'route': P.route, 'W': P.W, 'H': P.H + 40, 'title': 'User flow · Product page',
  'sub': 'From opening a product to adding it to the bag: looking, choosing options, stock, details and next steps. Each card shows whether the step is designed and in which Figma frame (Product Page Details section).',
  'has_x': True, 'label_at': {('S1', 'O1'): (P.COLX[3] - 26, P.M + 160)}})
open('/tmp/claude-0/s/893947392972/scratchpad/userflow/pdp-modern.html', 'w').write(html)
print(len(html))
