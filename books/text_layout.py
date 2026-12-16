"""Choose where a page's words sit on its picture, so the store preview and the printed book put them in the same place.

For each picture we try a few text boxes (top or bottom band of the page; on a spread, of the left or right page),
sized to the length of the words, and pick the calmest one: least detail and contrast behind the text.
We also pick dark or light lettering from how bright that area is. The words sit on a soft, see-through panel
in both the preview and the print, so they stay readable on any picture.

Box values are fractions of the picture: x, y, w, h (0 to 1). Used by build_books_json.py.
"""
from PIL import Image, ImageFilter
import numpy as np


def _busyness(gray, edges, box):
    h, w = gray.shape
    x, y, bw, bh = box
    x0, y0, x1, y1 = int(x * w), int(y * h), int((x + bw) * w), int((y + bh) * h)
    g = gray[y0:y1, x0:x1]
    e = edges[y0:y1, x0:x1]
    return float(e.mean()) * 2 + float(g.std()), float(g.mean())


def _height_for(chars, wide):
    # Fraction of page height the words need, by length. A spread's page is half the picture's width.
    per_line = 38 if wide else 44
    lines = max(1, -(-chars // per_line))
    return min(0.62, 0.1 + lines * 0.055)


def layout(path, text, wide):
    img = Image.open(path).convert('L')
    img.thumbnail((320, 320))
    gray = np.asarray(img, dtype=np.float32) / 255
    edges = np.asarray(img.filter(ImageFilter.FIND_EDGES), dtype=np.float32) / 255
    chars = len((text or '').strip())
    h = _height_for(chars, wide)
    m = 0.05  # margin from the page edge
    if wide:
        pages = [(0.0, 'left'), (0.5, 'right')]
        page_w = 0.5
    else:
        pages = [(0.0, 'page')]
        page_w = 1.0
    candidates = []
    for px, name in pages:
        for vy, vname in ((m, 'top'), (1 - m - h, 'bottom')):
            box = (px + page_w * 0.08, vy, page_w * 0.84, h)
            score, lum = _busyness(gray, edges, box)
            candidates.append((score, lum, box, f'{name}-{vname}'))
    score, lum, box, where = min(candidates, key=lambda c: c[0])
    return {
        'box': [round(v, 4) for v in box],
        'where': where,
        'tone': 'dark' if lum > 0.5 else 'light',
    }
