# 70M brand guideline

Source: [70m-brand-guideline.pdf](70m-brand-guideline.pdf) (14 pages, made by Flick, July 2026). The PDF is the authority; this is a summary for building the website.

## Colours

| Name | HEX | RGB | Use |
|---|---|---|---|
| Cool Black (navy) | `#092F64` | 10, 45, 100 | Primary colour; logo on light backgrounds |
| Soft Gray | `#E8E8E8` | 232, 232, 232 | Light backgrounds; logo on dark backgrounds |
| Black | `#111111` | 17, 17, 17 | Dark backgrounds, text |

The PDF also uses lighter blue panels, about `#0F4382` and `#0C3979`, and a page gray of about `#EFEFEF`. These are measured from the pages, not named in the palette.

## Typography

| Role | Font | Weights |
|---|---|---|
| Headlines, subheadings, highlights | Space Grotesk | Light to Bold |
| Body, captions, interface text | Inter | Light to Black |
| Arabic | IBM Plex Sans Arabic | Light to Bold |

The guideline names Inter for headings as well, but also gives headlines to Space Grotesk and sets its own headings in it. The old website design does the same, so the website follows that.

## Logo

Files in [`logo/`](logo), extracted as vectors from page 9 of the PDF:

| File | Use on |
|---|---|
| `70m-logo-navy.svg` | White or light gray |
| `70m-logo-soft-gray.svg` | Navy or black |
| `70m-logo-black.svg` | Light backgrounds, one-colour use |
| `70m-logo-white.svg` | Black, one-colour use |

- Minimum width: 200 px digital, 4 cm print.
- Clear space: the height of the "0" on all four sides; double it next to a sponsor logo.
- Do not: outline, warp or distort, use a gradient, change the placement of its parts, add effects, split it into two colours, place it on a busy background, or add text to it (including "Media").

## Brand introduction (page 2)

> 70 Media is a creative production powerhouse delivering large-scale brand experiences that fuse innovation, technology, and strategic storytelling. We specialize in transforming ideas into immersive realities through drone shows, experiential events, broadcast-grade productions, signage manufacturing, exhibitions, and integrated media solutions.
>
> With a strong focus on precision, creativity, and execution at scale, we help brands stand out, engage audiences, and create meaningful, lasting impressions across every touchpoint — from concept to full production delivery.

## Check with the brand designer

1. Black has its HEX printed as "T". `#111111` is worked out from its RGB value.
2. Cool Black's HEX and RGB do not match exactly (`#092F64` is 9, 47, 100), and its CMYK (60, 0, 55, 90) would print as a dark green, not navy. Do not use that CMYK for print.
3. The 200 px minimum is too wide for most website headers, especially on mobile. The old design shows the logo at roughly half that.
4. Clear space: the text says the full height of the "0", but the diagram uses a much smaller "0".
5. The company is called "70 Media" in the introduction, and "70M" or "Media 70M" elsewhere.
6. Typos: Sponser, priintingapplications, plaement, Meduim, Ligh, "Do Not any effects".

## Applying it to the Sterling template

- Replace the template's fonts and colours with the ones above.
- The hero's bright blue and cyan gradient is outside this palette. Use navy, or a photo with a navy overlay.
- Place the logo on a plain area, not directly over a busy photo or gradient.
