import sys
sys.path.insert(0, '/tmp/claude-0/s/893947392972/scratchpad/userflow')
import flowkit as K, build_pdpflow as P, build_searchflow as SF, build_userflow as CF
U='/tmp/claude-0/s/893947392972/scratchpad/userflow/'
P.NH = SF.NH = CF.NH = K.CARD_H
open(U+'pdp-v3.html','w').write(K.render({'mod': P, 'route': P.route, 'W': P.W, 'H': P.H + 40, 'title': 'User flow · Product page', 'sub': 'From opening a product to adding it to the bag. Each card shows whether the step is designed and in which Figma frame (product pages and the “Product page · other scenarios” section). Line colour = status of the step it leads to.', 'has_x': True, 'label_at': {('S1', 'O1'): (P.COLX[3] - 26, P.M + 160)}}))
open(U+'search-v3.html','w').write(K.render({'mod': SF, 'route': SF.route, 'W': SF.W, 'H': SF.H + 40, 'title': 'User flow · Search', 'sub': 'From starting a search to opening a product or adding to the bag. Each card shows whether the step is designed and in which Figma frame. Line colour = status of the step it leads to.', 'has_x': False,
  'label_at': {('T2', 'Q1'): (SF.COLX[2] - 40, SF.M + 30), ('T3', 'R1'): (SF.COLX[2] + 200, SF.M + 160), ('R0', 'T2'): (SF.COLX[2] - 26, SF.M + 150), ('E3', 'R1'): (SF.COLX[1] - 30, SF.M + 160), ('R2', 'N3'): (SF.COLX[5] + 140, SF.M - 254), ('A5', 'N1'): (SF.COLX[6] - 30, SF.M + 400), ('P2', 'A1'): (SF.COLX[4] + 145, 96)}}))
open(U+'cart-v3.html','w').write(K.render({'mod': CF, 'route': CF.path, 'W': CF.W, 'H': CF.H + 60, 'title': 'User flow · Cart → order complete', 'sub': 'Every path from adding to the bag to after the order. Each card shows whether the step is designed and in which Figma frame (Section 1, desktop + mobile). Line colour = status of the step it leads to.', 'has_x': True, 'has_exp': True,
  'label_at': {('D1', 'S1'): (CF.COLX[3] - 100, CF.MAIN_Y - 218), ('K2', 'K3'): (CF.COLX[2] + 80, CF.MAIN_Y - 206), ('Y1', 'Y4'): (CF.COLX[6] + CF.NW / 2 + 60, CF.MAIN_Y + 360), ('D4', 'O1'): (CF.COLX[5] + 150, CF.MAIN_Y + 600), ('E2', 'K1'): (CF.COLX[5] + 150, CF.MAIN_Y + 560), ('E1', 'Y1'): (CF.COLX[7] - 26, CF.MAIN_Y - 100)}}))
print('done')
