# User flow: product page (25 Dec 2026)

Figma page "User flow · Product page · 25 Dec 2026". Seven stages (arrive, look at it, choose options, in stock?,
check the details, decide, next step), 24 steps. Coverage is checked against the team's section
"Product Page Details- op2" (Website UI page, 333:10407): V1, V2, V3 desktop; MV1 full length, MV1 sticky bar, MV2
compare sizes on mobile.

20 scenarios: 8 designed (add to bag, change size and colour, link to an option, sold out, details sections,
3D files, sticky bar, related products with options), 7 partly (compare sizes on desktop, zoom, 3D viewer, AR,
Pay in 4 details, Complete the set, save or share), 5 not designed (Notify me sign-up, reviews and questions,
delivery estimate for my area, discontinued product, Arabic).

Gap to fix: "Complete the set" on the Soto pages still shows the Moors sofa's text ("A pair, 210 cm",
"Buy 2 together for 14,300 AED").

Built with `src/flowkit.py` (same style as the search and cart flows).

Neutral palette (25 Dec): off-white dot grid, white cards with grey borders, black main flow, light-grey other paths; colour only for meaning (green yes / designed, red no / back, amber partly, blue outside screen); white label pills. No brand colours.

Update 28 Dec: line colour = status of the step it leads to (green designed, red needs design, black partly, blue leaves our screens, grey continues in another flow, grey dashed back/retry/errors; main path thicker). Coverage updated for the new product-page scenarios and the mobile cart/checkout/order frames. Boards are on the User Flow page of the "Setinone.ae – Website" file.
