# Cart & bag flow review (25 Dec 2026)

Figma: Website UI page, section "Cart-Bag" (290:13177). The same notes are on the canvas as "Review notes · 25 Dec".

## Spacing rules applied (desktop, 8 px grid)
- Content width 1280 px (80 px margins at 1440); order summary columns pulled back inside (were 4 px over).
- Header → first content 24 · title → main content 32 · related blocks 24 · major sections 64 · last section → footer 80.
- Order confirmed: 32 between cards, 24 between columns. Checkout: 24 between form cards, 40 px gutter.
- Mobile (to build): 16 px margins, 40 between sections, 16 inside cards, 56 before footer.

Measured gaps before → after: empty bag 21/22/24/36/40/44, footer 57 → 24/32/24/64/64/64, footer 80;
cart 16/24/40/44, footer 5 → 24/32/64/64, footer 80; checkout 16/24, footer 60 → 24/32, footer 80;
order confirmed 24/24, footer 72 → 24/32, footer 80.

## Fixed
- Checkout totals (were 12-item 23,836 / 18,572 / 4,643) → 16,100 for 5 items, 7 pieces; Tabby/Tamara 4,025; savings row hidden.
- Drawer totals → 15,548 and 3,887; states drawer instalment → 3,550.
- Invisible white subtitle on checkout; typos "Deliver Details", "dived your payment".
- "Colour" spelling and sentence case throughout; personal email replaced with the placeholder.
- Low-contrast greys darkened; text under 12 px raised to 12 px (incl. the product card component).

## Decisions needed
1. Delivery promise conflicts (2–4 / 3–5 days on lines, "within 48 hours" in summary and confirmation, a chosen slot in checkout).
2. Assembly included or not (live checkout says delivery only).
3. Custom checkout layout needs Shopify Plus, or move day picker and gift note to the cart.
4. Order confirmed should show the chosen slot if the picker stays.
5. Replace placeholders (customer, order and invoice numbers, dates, card).

## Missing for hand-off
Mobile versions; error states (declined card, 3-D Secure, BNPL declined, address errors, sold out or price change,
session expired); loading, signed-in vs guest, Arabic RTL; track-order page, order email and WhatsApp message, invoice PDF.
