# Cart page /cart (24 Dec 2026)

New design of https://setinone.ae/cart, matching the bag drawer and checkout in `reports/cart-checkout/`.
In Figma: page "Cart & checkout · 24 Dec 2026", row "Cart page (/cart)": desktop (6), empty (6b), mobile first screen
with sticky Checkout, mobile full length (M6) and mobile empty (M6b), with the fixed home header and footer.

What changes from the live page (screenshots in `img/live/`, captured with two Casa Vincenzo items):

1. Lines show large photos, colour, stock, delivery and assembly, Save for later and Remove.
2. Full summary: savings, delivery and assembly, total with VAT, Tabby and Tamara split, discount or gift card code, Apple Pay and Google Pay.
3. Delivery day and time picker (needs a date-picker app) and a labelled gift note (Shopify's cart note).
4. Saved for later and "You may also like"; the empty bag gets wishlist, categories and popular products.
5. Mobile: no app banner over the cart, and a sticky Checkout bar with the total.

Bug on the live page: each cart line has a hidden label "Translation missing: en.cart.general.total_line_price",
which screen readers read out. Add the missing key to the theme's English locale file.

- `cart-page.html`: the page bodies (Figma import source); `img/`: renders.
- `src/build_cartpage.py` (uses `reports/cart-checkout/src/build_cart.py`), `src/cap.js` (live capture).
