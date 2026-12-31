# What to collect

| Needed | Used for | If it is missing |
|---|---|---|
| Name, brand, link | Titles, file names | Ask |
| Width, depth, height (cm) for each size | True scale | Measure from photos with one known size, and mark it as an estimate |
| Front photo, straight on | Proportions, height check | Ask; an angled photo gives a weaker result |
| Side and top photo | Depth, arm and back shape | Estimate from the angled photo and say so |
| Back photo | Back view | Model it plain and list it as a guess |
| Colours with a close-up of each | Swatches and textures | Average the middle of the website swatch |
| Materials | Surface and legs | Judge from photos |
| Seat height, arm height | Outline drawing | Measure from the photo and set `outline_note` |

Things worth checking on the page: two sizes with the same width, a size that is listed but sold out, a dimension picture
that was stretched to fit its label, and loose cushions included in the height. Report them; don't silently pick one.

If a site rate-limits or blocks a request, slow down or ask for the photos. Setinone images are also served from
`setinone.ae/cdn/shop/files/...`.

Look at every photo before calling a size or colour missing. Setinone often shows the measurements in a pencil sketch among
the photos while the Dimensions text is empty, and colours are product options (add `.json` to a Shopify product address).

# A list of products

1. Put the list in a table first: product, sizes, colours, photos available, 3D file available, missing.
2. Send the user one message with everything missing, instead of asking product by product.
3. Start with the products that have complete information. Do one of each type (sofa, table, lamp) first and get the look
   approved, then reuse that `model.py` for similar ones.
4. Easier: tables, shelves, cabinets, simple lamps, blocky sofas. Harder: tufting, rope, wicker, carving, draped fabric.
   Say early when a product needs the brand's 3D file or a 3D artist.
5. Commit after each product so nothing is lost if the session ends.
