# Cart drawer and checkout (24 Dec 2026)

The bag opens as a side drawer on the product page, then a three-step checkout. In Figma: page
"Cart & checkout · 24 Dec 2026" (file 6Hyz9y8UoixIYjJHqIn0d0), built on the team's Moors Modular Sofa product page.

| Step | Desktop | Mobile |
|---|---|---|
| Add to cart | 1 · bag drawer slides in over the product page | M1 · sticky Add to cart bar, M2 · bag sheet |
| Bag states | 2a · empty, 2b · stock limit, removed with Undo, code applied, updating | (same components) |
| Details and delivery day | 3 | M3 |
| Payment (card, Apple Pay, Tabby, Tamara) | 4 | M4 |
| Order confirmed | 5 | M5 |

Shopify fit: the drawer, states and sticky bar are theme work on any plan. Checkout follows Shopify's checkout order and branding;
the delivery day and time picker needs a date-picker app in the bag, or Shopify Plus checkout extensions. The thank-you page can be customised on every plan.

Open: confirm the delivery and assembly fee (shown as Free), the delivery windows, and Apple Pay / Google Pay in Shopify Payments.
Names, order number and code are placeholders.

- `cart-and-checkout.html`: all 11 screens as HTML (the Figma import source).
- `img/`: renders (`s01`–`s11`).
- `src/build_cart.py`: builds the HTML.

## Update: options in the bag (24 Dec)
Every bag, cart and checkout line names its options ("Colour: Tan leather · Size: One piece"), and bag and cart lines
have **Edit** / **Edit options**. New states in Figma: **2c** (drawer, line expanded with size cards and fabric swatches,
shown with Soto Sofa 4 Seater · Oyster, totals 12,689 AED), **M2b** (mobile edit sheet over the bag) and **6c** (cart-page
line expanded in place). They use the Option card and Color swatch components from the product-variants page.
