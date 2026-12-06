"""Photo + engraved twin -> the renewal deck's nature pictures.

python3 make_renewal_art.py SOURCE_DIR OUT_DIR CHECK_DIR

SOURCE_DIR holds raw/<name>.png (the photographs) and twins/<name>.png (each
photograph's engraved twin, traced line for line). OUT_DIR gets <name>.webp (the
engraving, forest ink on white) and <name>-photo.webp; CHECK_DIR gets the two
multiplied together, to check that the lines sit on the photograph.
"""
import sys, os
from PIL import Image, ImageOps, ImageChops, ImageFilter
R, OUT, CHK = sys.argv[1:4]
FOREST = (44, 78, 37)
PAIRS = {  # name: (raw photo, twin, output width)
    'seasons': ('seasons-b', 'seasons', 2400),
    'trail':   ('trail-b',   'trail',   2400),
    'rings':   ('rings-a',   'rings',   1920),
    'fern':    ('fern-b',    'fern',    1920),
    'dawn':    ('dawn-a',    'dawn',    2200),
    'birch':   ('birch-b',   'birch',   1200),
}

def ink(im):
    """Green ink on clean white paper: only the lines survive a multiply onto the page."""
    g = ImageOps.autocontrast(im.convert('L'), cutoff=(1, 0))
    g = g.point([min(255, round(255 * min(1.0, (i / 255) / 0.90) ** 1.15)) for i in range(256)])
    return ImageOps.colorize(g, FOREST, (255, 255, 255))

def fit(im, w):
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

for name, (raw, tw, w) in PAIRS.items():
    photo = fit(Image.open(f'{R}/raw/{raw}.png').convert('RGB'), w)
    twin = Image.open(f'{R}/twins/{tw}.png').convert('RGB').resize(photo.size, Image.LANCZOS)
    eng = ink(twin)
    photo.save(f'{OUT}/{name}-photo.webp', quality=82, method=6)
    eng.save(f'{OUT}/{name}.webp', quality=62, method=6)
    # registration check: the engraving's lines multiplied over the photo, small
    chk = ImageChops.multiply(photo, eng.convert('RGB'))
    fit(chk, 1200).save(f'{CHK}/{name}-reg.jpg', quality=80)
    print(name, photo.size, os.path.getsize(f'{OUT}/{name}-photo.webp') // 1024, 'KB photo',
          os.path.getsize(f'{OUT}/{name}.webp') // 1024, 'KB ink')
