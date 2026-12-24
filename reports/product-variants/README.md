# Product page with options (variants): Soto Sofa (24 Dec 2026)

Figma page "Product page · variants · 24 Dec 2026" (file 6Hyz9y8UoixIYjJHqIn0d0). Built on the team's product page
(Moors Modular Sofa layout), the team's **Color swatch** component (new `State=Sold out` variant added) and a new
**Option card** component (`State` = Default / Selected / Sold out; Title, Detail, Price text).

## Screens
| Frame | What it shows |
|---|---|
| V1 | Default: 4 Seater, Oyster (the variant in the shared link). No Oyster photo for the 4 Seater, so the photo carries "Photo shows Pearl River". |
| V2 | After choosing 3 Seater and Coffee: price 5,900, Coffee photos, code SO-SOT-260-3-FABRIC-5. |
| V3 | Example sold-out combination (4 Seater, Sage Grey): struck swatch, warning, "Switch to 3 Seater", Notify me. All real variants are in stock today. |
| MV1 | Mobile, full length, and first screen with a sticky bar showing the chosen size and colour. |
| MV2 | Mobile "Compare sizes" sheet. |
| Variant patterns | Colour, size/dimensions, material, long-list dropdown; states; rules. |

## Live product data (`data/`)
- `soto-sofa-4-seater`: one option, Color (Pearl River, Oyster, Oat, Steel, Coffee, Sage Grey), 8,490 AED, all in stock, 2 photos.
- `soto-sofa-3-seater`: same colours, 5,900 AED, a photo per colour.
- Widths 260 and 360 cm are taken from the product codes (SO-SOT-260 / SO-SOT-360).

## Data to fix
1. Title "Soto Sofa - ↵ 4 Seater" has a stray dash and line break.
2. 4 Seater: add a photo per colour.
3. Add depth and height for both sizes.
4. Link the two products into one Size picker (Shopify combined listings, or a shared "size group" field).

## Update: sections open (24 Dec)
V1, V2, V3 and MV1 now show Description, Specifications, Material and Dimensions open, using the team's all-open design
(frames 263:8042 desktop, 263:8551 mobile). Values follow the chosen variant: colour, size and width (260 / 360 cm),
fabric close-up cropped from Soto's own photo in that colour, front view of the chosen size. Missing data (filling,
seat feel, cushions, depth, height) is marked "To add" in amber. 3D downloads are hidden.
