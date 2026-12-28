"""User flow: product page (team section "Product Page Details- op2", 333:10407). Data module for flowkit."""
COLX = [60 + i * 370 for i in range(7)]
NW, NH = 290, 104
M = 620
STAGES = ["Arrive", "Look at it", "Choose options", "In stock?", "Check the details", "Decide", "Next step"]
N = {
 'A2': (0, M - 200, 'd', 'Open a shared link', 'Link to one option (?variant=) opens that size and colour', 'V1 (option from the link)'),
 'A1': (0, M, 'd', 'Open the product', 'From search, a category or the home page', 'V1 · desktop; MV1 · mobile'),
 'A3': (0, M + 220, 'd', 'Arrive from Google or an ad', 'Breadcrumb to the category', 'V1 (breadcrumb)'),
 'A4': (0, M + 440, 'd', 'Product no longer available', 'Discontinued page with similar sofas', 'S19 · desktop + mobile'),
 'L2': (1, M - 420, 'd', '3D view', 'Turn and zoom the model, dimensions on', 'S11 + S12 · desktop + mobile'),
 'L3': (1, M - 200, 'd', 'Full-screen zoom', 'Lightbox, zoom, thumbnails / pinch on mobile', 'S10 · desktop + mobile'),
 'L1': (1, M, 'd', 'Browse the photos', 'Gallery and thumbnails; “Photo shows Pearl River” when a colour has no photo', 'V1 · V2'),
 'L4': (1, M + 220, 'x', 'View in your room (AR)', 'QR code on desktop, button on mobile; phone camera does the rest', 'Phone AR screen'),
 'O2': (2, M - 200, 'd', 'Compare sizes', 'Widths to scale, seats and prices side by side', 'S9 · desktop + mobile'),
 'O1': (2, M, 'd', 'Pick size and colour', 'Size cards with width and price; fabric swatches; price, photos and code update', 'V1 · V2'),
 'O3': (2, M + 220, 'd', 'Only one option', 'Shown as plain text (Material: Fabric)', 'V1'),
 'Q1': (3, M, 'q', 'Chosen option in stock?', '', ''),
 'S1': (3, M + 220, 'd', 'Sold out', 'Struck swatch, warning, switch to the size in stock, Notify me', 'V3 · sold out'),
 'S2': (3, M + 440, 'd', 'Notify me sign-up', 'Email or WhatsApp, then “You’re on the list”', 'S16 form + done · desktop + mobile'),
 'D3': (4, M - 420, 'd', 'Pay in 4 (Tabby / Tamara)', 'Plan pop-up: 4 × 2,122.50 AED, no fees', 'S13 · desktop + mobile'),
 'D2': (4, M - 200, 'd', 'Delivery, warranty, returns', '48 hours with assembly; date for my emirate', 'Product page; S18 delivery to my area'),
 'D1': (4, M, 'd', 'Read the details', 'Description, specifications, material, dimensions (cm / inches)', 'V1 · V2 · V3 (sections open)'),
 'D4': (4, M + 220, 'd', 'Download 3D files', 'GLB and USDZ for design software and iPhone', 'MV1 · mobile'),
 'D5': (4, M + 440, 'd', 'Reviews and questions', 'Ratings, buyer photos, Q&A (example content)', 'S17 · desktop + mobile'),
 'B2': (5, M - 200, 'd', 'Complete the set', 'Buy 2 together (pieces that pair)', 'Moors product page'),
 'B1': (5, M, 'd', 'Add to cart', 'Quantity and Add to cart', 'V1 · V2'),
 'B4': (5, M + 220, 'd', 'Sticky Add to cart (mobile)', 'Shows the chosen size, colour and price', 'MV1 · first screen'),
 'B3': (5, M + 440, 'd', 'Save or share', 'Saved message, share menu / phone share sheet', 'S15 · desktop + mobile'),
 'N2': (6, M - 200, 'd', 'Related products', '“Choose options” for products with options', 'MV1 (related products)'),
 'N1': (6, M, 'd', 'Bag drawer', 'Continues in the cart → order flow', 'S1 · desktop + mobile sheet'),
 'N3': (6, M + 440, 'n', 'Wishlist', 'Saved items page', ''),
}
MAIN = ['A1', 'L1', 'O1', 'Q1', 'D1', 'B1', 'N1']
E = []
def e(a, b, st='br', lab='', r='h'): E.append((a, b, st, lab, r))
for a, b in zip(MAIN, MAIN[1:]): e(a, b, 'main', {'A1': '', 'L1': '', 'O1': '', 'Q1': 'Yes', 'D1': '', 'B1': ''}[a])
e('A2', 'L1', 'cov', 'option preselected'); e('A3', 'L1', 'br'); e('A3', 'A4', 'back', 'discontinued', 'v')
e('L1', 'L3', 'br', 'expand', 'v'); e('L3', 'L2', 'br', '3D tab', 'v'); e('L1', 'L4', 'br', 'View in your room', 'v')
e('O1', 'O2', 'br', 'Compare sizes', 'v'); e('O1', 'O3', 'br', '', 'v')
e('Q1', 'S1', 'br', 'No', 'v'); e('S1', 'S2', 'br', 'Notify me', 'v'); e('S1', 'O1', 'back', 'switch size', 'back')
e('D1', 'D2', 'br', '', 'v'); e('D2', 'D3', 'br', '', 'v'); e('D1', 'D4', 'br', '', 'v'); e('D4', 'D5', 'br', '', 'v')
e('D1', 'B4', 'cov', 'scrolled (mobile)'); e('D1', 'B3', 'br')
e('B1', 'B2', 'br', 'bundle', 'v'); e('B2', 'N2', 'br'); e('B4', 'N1', 'cov'); e('B3', 'N3', 'br', 'save')
def box(k):
    c, y, kind, *_ = N[k]
    return COLX[c], y, NW, (88 if kind == 'q' else NH)
def A(k, s):
    x, y, w, h = box(k)
    return {'l': (x, y + h / 2), 'r': (x + w, y + h / 2), 't': (x + w / 2, y), 'b': (x + w / 2, y + h)}[s]
def route(a, b, r):
    if r == 'v':
        ay, by = box(a)[1], box(b)[1]
        (x1, y1), (x2, y2) = (A(a, 'b'), A(b, 't')) if by > ay else (A(a, 't'), A(b, 'b'))
        return f'M{x1} {y1} V{y2}', (x2, y2), 'down' if by > ay else 'up'
    if r == 'back':
        x1, y1 = A(a, 'l'); xb, yb, wb, hb = box(b); xl = COLX[3] - 26
        return f'M{x1} {y1} H{xl} V{yb + 96} H{xb + wb}', (xb + wb, yb + 96), 'left'
    x1, y1 = A(a, 'r'); x2, y2 = A(b, 'l')
    if abs(y1 - y2) < 1: return f'M{x1} {y1} H{x2}', (x2, y2), 'right'
    mx = (x1 + x2) / 2
    return f'M{x1} {y1} H{mx} V{y2} H{x2}', (x2, y2), 'right'
SC = [
 ("S1", "Open a product and add it to the bag", "Product page → options → Add to cart → bag drawer", "d"),
 ("S2", "Change size and colour", "Price, photos and product code update", "d"),
 ("S3", "Open a link to a specific option", "?variant= opens that size and colour", "d"),
 ("S4", "Chosen option is sold out", "Switch to a size in stock, or Notify me", "d"),
 ("S5", "Read specs, material and dimensions", "Open sections; cm / inches", "d"),
 ("S6", "Download 3D files", "GLB and USDZ", "d"),
 ("S7", "Add to cart from the sticky bar (mobile)", "Bar shows size, colour and price", "d"),
 ("S8", "Related products with options", "“Choose options” opens that product", "d"),
 ("S9", "Compare sizes", "Desktop pop-up and mobile sheet", "d"),
 ("S10", "Full-screen photo zoom", "Desktop lightbox, mobile pinch zoom", "d"),
 ("S11", "3D view", "Turn, zoom, dimensions on", "d"),
 ("S12", "View in your room (AR)", "QR card on desktop, button on mobile; the AR view is the phone's", "d"),
 ("S13", "Pay in 4 details", "Tabby / Tamara plan pop-up and sheet", "d"),
 ("S14", "Complete the set (buy 2)", "Moors: one piece + one piece = a pair", "d"),
 ("S15", "Save to wishlist or share", "Saved message, share menu, phone share sheet", "d"),
 ("S16", "Notify me sign-up", "Form and “You're on the list”", "d"),
 ("S17", "Reviews and questions", "Section with example content: replace with real reviews", "d"),
 ("S18", "Delivery estimate for my area", "Pick an emirate, see the delivery date (example dates)", "d"),
 ("S19", "Product no longer available", "Discontinued page with similar sofas", "d"),
 ("S20", "Product page in Arabic", "Right-to-left layout", "n"),
]
W, H = 60 + 7 * 370, 1420
