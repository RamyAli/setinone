# Setinone.ae – clickable prototype (Framer)

Live prototype: https://setinone.framer.ai

Framer project: https://framer.com/projects/KnIgkDz2zyifBOj1VBc1 ("Setinone.ae – Prototype")

The Home page holds one code component, `SetinonePrototype.tsx` (a copy is in this folder).
It shows the pages designed in Figma (file "Setinone.ae – Website") and adds live behaviour on top.

## What you can do

| Where | Action | Result |
|---|---|---|
| Home, any product card | Click the card | Opens one of the two product pages (Soto sofa or Moors sofa), mixed per product |
| Home, any product card | Add to cart | Bag drawer opens; the card button turns into a − 1 + stepper; header count updates |
| Product page | Add to cart | Adds Soto (8,490) or Moors (7,150) and opens the bag drawer |
| Product page, after scrolling past Add to cart | Floating add to cart appears at the bottom centre | Pick an option (price updates), Add to cart adds that option and opens the bag drawer; hides near the footer |
| Bag drawer / cart page | +, −, trash, Remove | Quantities, line totals, subtotal, instalments and header count update; last item removed shows the empty bag |
| Bag drawer | Checkout / View bag | Checkout page / live cart page |
| Header | Logo / Bag | Home / bag drawer (cart page on checkout and order pages) |
| Checkout | Back to bag / Place order | Cart page / order confirmed (the bag is cleared) |
| Order confirmed | Continue shopping or Track my order | Home |

The bag is kept in the browser (localStorage), so a reload keeps it.

## Desktop and mobile

Under 810 px wide the component switches to the 390 mobile designs. On mobile the four product rows
are live cards that scroll sideways. The Framer page has a 390 px Phone breakpoint so both can be previewed on the canvas.

## Not live (shown as designed)

The product pages, checkout and order-confirmed pages are the Figma designs as images: their details do not change.
Only the hotspots listed above are clickable; other links (menus, search, Shop the Look, category tiles) do nothing.

Product card → product page mix:
Soto: wreath, garland, arco, dolly, molaro, ardelle, harbor, milo, briar, vale.
Moors: nutcracker, birch, peppermint, marion, aster, cove, forma, marin, sora, alder.
