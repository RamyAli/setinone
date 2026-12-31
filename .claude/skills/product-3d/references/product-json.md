# product.json

```json
{
 "slug": "soto-sofa",            file names; lowercase with hyphens
 "name": "Soto Sofa",
 "brand": "Collide",
 "surface": "weave",             main material: weave, wood or plain (leather, paint, stone, velvet)
 "roughness": 0.5,               optional; 0 is glossy, 1 is matt
 "default_colour": "Oyster",
 "colours": [{"name": "Oyster", "rgb": [153, 147, 142], "smooth": false}],
 "sizes": [{"id": "4-seater", "label": "4 seater", "w": 360, "d": 100, "h": 70,
            "extra": [{"label": "Seat", "view": "front", "cm": 43}]}],
 "image_size": "4-seater",       optional; which size the main images show (default: first)
 "extra_images": [{"size": "3-seater", "colour": "Steel", "view": "angle", "caption": "3 seater in Steel"}],
 "file_note": "...",             optional; one line in the READ-ME of every download
 "texture_strength": 0.6,         optional; lower makes the weave or wood pattern quieter (default 1)
 "materials": [{"name": "Leather", "where": "Back and right seat", "rgb": [141, 121, 101]}],   optional; named in the menu
 "outline_note": "...",          optional; shown under the outline
 "listed_image": {"src": "dimensions.png", "caption": "..."},      optional; put the file in viewer/
 "review": {"title": "...", "text": "...", "images": [{"src": "photo.jpg", "caption": "..."}], "check": ["..."]}
}
```

The real file must be plain JSON without the comments.

- `rgb` is the colour of the material in neutral light (0-255). Photos of a lit product look lighter than the material, so
  prefer the swatch, and compare a draft with the photo.
- `smooth: true` drops the weave pattern for one colour, for velvet-like cloth.
- `extra` allows one height for the front view and one for the side view. Labels need to be short.
- Extra keys in a size (`seats`, `drawers`) are passed to `model.py`, so one function can build every size.
- One size or one colour hides that control.
- Colours apply to the main material. Legs, metal and stone keep one colour.
