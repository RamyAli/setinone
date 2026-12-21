# Re-running the home page audit

Needs Node with Playwright (Chromium) and Python 3 with numpy, pillow and opencv-python-headless.

```bash
mkdir -p /tmp/cap reports/home-ui-ux/img
node reports/home-ui-ux/tools/final.js /tmp/cap      # capture desktop + mobile, element data
python3 reports/home-ui-ux/tools/stitch.py /tmp/cap  # build full-page images
python3 reports/home-ui-ux/tools/analyze.py /tmp/cap reports/home-ui-ux/img   # heatmaps, focus, contrast, clarity
```

`img/metrics.json` holds every number used in `index.html`. Compare clarity scores between runs,
not against third-party tools: the score is this audit's own transparent heuristic.
