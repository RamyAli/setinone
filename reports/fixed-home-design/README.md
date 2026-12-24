# Home design: fixed version (24 Dec 2026)

A copy of the team's home design (Figma file 6Hyz9y8UoixIYjJHqIn0d0, page "Website UI", frame 243:19656)
with the findings from `reports/compare-new-design/` fixed. It is on the Figma page
"Home – fixed · 24 Dec 2026" (frame 269:6448), with a change log beside it (276:7109). The original is unchanged.

| Desktop, same audit model | Live site | Team design | Fixed |
|---|---|---|---|
| Clarity score, first screen | 64 | 55 | 71 |
| Live headline on screen 1 | No | No | Yes (H1) |
| Page length | 8.5 screens | 14.8 screens | 12.1 screens |
| Text under 12 px | 0 | 61 | 0 |
| Text failing contrast (solid backgrounds) | 23 | 47 | 0 |
| H1 headings | 0 | 5 | 1 |

Open items for the team: confirm the delivery line, replace the placeholder Christmas products and prices,
swap the Christmas copy before the 30 Dec go-live, move the search change into the Header component,
and update the mobile frame.

- `img/`: render, first-screen heatmap and focus map, `scores.json`.
- `src/`: `compare_fixed.py` (needs `reports/home-ui-ux/tools/analyze.py`) and the first-screen layout data.
