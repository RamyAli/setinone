---
name: product-3d
description: Turn a furniture or decor product into a complete 3D product package in the approved Setinone style - a 3D model at real size, a glass-menu viewer (size, view, colour, dimension lines), downloads with file sizes for iPhone/iPad, Android, architecture and 3D programs, square studio images (front, side, back, top, angle, close-up) and an outline drawing. Use this whenever the user gives a product, a product link, photos or a list of products and wants 3D, a render, AR, dimensions or outline drawings, studio images, or "the same as Soto", even if they don't say "3D model" or name this skill.
---

# Product 3D

One folder per product, two small inputs, one command. The style (menu, lines, studio, downloads) lives in the shared
template, so every product looks the same and a style change is made once, here.

```
models/<slug>/product.json   settings: name, sizes, colours, notes
models/<slug>/model.py       the shape
models/<slug>/viewer/        output: a complete folder to upload or publish
```

Approved references. Read the closest one's two files before writing new ones:

- `models/soto-sofa`: blocky modular shape, several sizes and colours
- `models/dune-harmony-sofa`: soft, plump cushions, fabric and leather
- `models/cove-lounge-chair`: armchair with thick rounded arms and a bent metal tube
- `models/neospace-2-seater-sofa`: padded roll that curves from arm to back, with wood inlays

## Setup (once per session)

Blender comes as a Python package (about 430 MB) and needs Python 3.13.

```bash
uv venv -q -p 3.13 /tmp/b3d && uv pip install -q -p /tmp/b3d/bin/python bpy==5.3.1 ezdxf==1.4.5 pillow
```

## The product list page

The user fills in products (from links, Excel, PDF, Word or photos) on a private page, source `assets/intake.html`:
https://claude.ai/artifact/8ECouBtEzRz1sZXnJPHKh3 When they say "Build my 3D product list", read `references/intake-page.md` first.

## Steps for each product

**1. Gather.** Collect name, brand, width, depth, height for every size, colours, materials and photos. Look at the product
page yourself before asking: Setinone pages often have the dimensions, swatches and front, side and top pictures.
`references/intake.md` lists what is needed, what to do when something is missing, and how to handle a long list.
A brand's own 3D file (GLB, FBX, OBJ, STEP) beats modelling from photos, so ask for it when the shape is ornate.

**2. Check the listed size against the photos.** Listed sizes can be wrong, and architects rely on them. Soto was listed at
90 cm high but its back is about 70 cm; 90 was the top of the loose cushions. Use `scripts/measure_photo.py` on a front
photo (its header explains the input). If the result differs from the listing by more than about 8%, tell the user, show
the evidence, and let them choose which number to use.

**3. Write `product.json` and `model.py`.** See `references/product-json.md` and `references/modelling.md`.

**4. Draft, look, fix.** Under a minute for a sofa.

```bash
/tmp/b3d/bin/python .claude/skills/product-3d/scripts/pipeline.py models/<slug> --draft
```

Open the draft images next to the photos and compare the silhouette, proportions, gaps, legs and colour. This is where
quality comes from, so repeat until they match. Fix any `WARNING` about stretching in `model.py`.

**5. Final build.** Run the same command without `--draft`, in the background: each full-size image takes one to two
minutes and uses every core, so build products one after another, not in parallel. If a build is
interrupted, run it again with `--resume`: finished images are kept.

**6. Check.** Both must end in `ALL OK`. `shoot.js` also writes the square outline images into `viewer/`.

```bash
/tmp/b3d/bin/python .claude/skills/product-3d/scripts/check.py models/<slug>
node .claude/skills/product-3d/scripts/shoot.js models/<slug> <scratch_dir>/shots
```

Look at the screenshots too: labels off the product, nothing cut off, colours believable.

**7. Deliver.** Commit `product.json`, `model.py` and `viewer/`, and show the user the viewer page. When publishing it as
a Claude artifact, send every file in `viewer/`, declare the `downloads` capability first, and say that people outside the
organisation can't load the model or download there. Shoppers need the `viewer/` folder on the store's own website, where
phones get the file directly instead of a ZIP.

Finish with a short list of what is estimated or guessed (often the back, seat height and exact colours) and what the user
should confirm. For a list of products, give one table: product, status, what is missing.

## What the user already decided

Keep these unless they ask for a change:

- Glass (iOS style) menu on the right, sofa full screen behind it, all controls on one screen; bottom sheet on phones.
- Menu order: size, view (angle, front, side, back, top), colour swatches, dimensions switch, download.
- Dimension lines with end marks and dashed guides, labels outside the product, in cm.
- Download asks "Where will you use it?" and shows each file size.
- Square studio images, plus an outline drawing with measurements.
- Plain wording for shoppers. Never state an estimate as a confirmed brand figure.

`review` in `product.json` adds notes for the team at the bottom of the page. Remove it for the version shoppers see.
