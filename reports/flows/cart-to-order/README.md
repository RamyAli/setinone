# User flow: cart → order complete (25 Dec 2026)

Figma page "User flow · Cart → order complete · 25 Dec 2026". Ten stages (product page, bag drawer, cart page, account,
address, delivery slot, payment, final checks, order confirmed, after the order), 31 steps and 37 paths.

Colour code: green = designed (the box names the Figma frame in the Cart-Bag section), amber = partly designed,
grey dashed = not designed, blue dashed = outside screen (Apple Pay sheet, Tabby/Tamara, bank), yellow = decision.
The thick green line is the main flow.

18 scenarios: 7 designed (main flow, checkout from drawer, edit options, quantity/remove/stock limit, empty bag,
sold-out option, new address), 5 partly (discount code, Apple Pay express, Tabby/Tamara, no delivery slot, after the
order), 6 not designed (guest checkout, sign in, address problems, 3-D Secure / declined, sold out or price change at the
last step, mobile).

- `user-flow-cart-to-order.html` (Figma import source), `.jpg` render, `src/build_userflow.py`.

Saved for later (25 Dec): design the 6 missing scenarios: guest checkout, sign in during checkout, address problems,
3-D Secure and declined payment, sold out or price change at the last step, and mobile versions.

Restyled 25 Dec (src/flowkit.py): dot-grid canvas, stage columns with designed counts, cards with status badges and a Frame / Has / Status row, curved connectors with ports, pill labels, Yes/No decision cards, scenarios grouped in three columns.

Neutral palette (25 Dec): off-white dot grid, white cards with grey borders, black main flow, light-grey other paths; colour only for meaning (green yes / designed, red no / back, amber partly, blue outside screen); white label pills. No brand colours.

Update 28 Dec: line colour = status of the step it leads to (green designed, red needs design, black partly, blue leaves our screens, grey continues in another flow, grey dashed back/retry/errors; main path thicker). Coverage updated for the new product-page scenarios and the mobile cart/checkout/order frames. Boards are on the User Flow page of the "Setinone.ae – Website" file.
