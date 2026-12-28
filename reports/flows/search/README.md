# User flow: search (25 Dec 2026)

Figma page "User flow · Search · 25 Dec 2026". Seven stages (start a search, typing, results found?, results page,
refine, act on a result, next step), 27 steps, 30 paths. Coverage is checked against the team's Search section
(Website UI page, 243:18319): results for "sofa" on desktop (option B, all filters open) and mobile, mobile filters
(closed and all open), the mobile search card and filter-option components.

19 scenarios: 8 designed (search and results, desktop filters, mobile filters, category chips, colour on card,
add to cart from results, open a product, landing from Google), 4 partly (sort menu, applied filters and count,
wishlist, photo search), 7 not designed (suggestions while typing, recent and trending, no results / spelling,
0 results after filters, load more and back, quick add for products with options, Arabic search).

Note: "Suggestions while typing" sits on the main path but is not designed yet.

Restyled 25 Dec (src/flowkit.py): dot-grid canvas, stage columns with designed counts, cards with status badges and a Frame / Has / Status row, curved connectors with ports, pill labels, Yes/No decision cards, scenarios grouped in three columns.

Neutral palette (25 Dec): off-white dot grid, white cards with grey borders, black main flow, light-grey other paths; colour only for meaning (green yes / designed, red no / back, amber partly, blue outside screen); white label pills. No brand colours.

Update 28 Dec: line colour = status of the step it leads to (green designed, red needs design, black partly, blue leaves our screens, grey continues in another flow, grey dashed back/retry/errors; main path thicker). Coverage updated for the new product-page scenarios and the mobile cart/checkout/order frames. Boards are on the User Flow page of the "Setinone.ae – Website" file.
