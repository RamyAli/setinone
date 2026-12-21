import json, sys
import numpy as np
from PIL import Image
CAP = sys.argv[1]
for n in ['desktop', 'mobile']:
    d = json.load(open(f'{CAP}/{n}-frames.json'))
    W, VH = Image.open(d['frames'][0]['file']).size
    out = Image.new('RGB', (W, d['h']), 'white')
    for f in d['frames']:
        im = Image.open(f['file']).convert('RGB')
        out.paste(im.crop((0, f['from'], W, VH)), (0, f['y'] + f['from']))
    a = np.asarray(out).astype(int)
    end = int(np.where(np.abs(a - 255).sum(axis=(1, 2)) > 0)[0].max() + 1)
    out.crop((0, 0, W, end)).save(f'{CAP}/{n}-stitched.png'); print(n, W, end)
