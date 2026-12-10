"""Loyalty card and stamp styles: the same art as the PNGs, packed in one CSS file each
so organisers can upload them in the admin panel when they create a loyalty card.

Format (version 1). Only custom properties are read; the rest is ordinary CSS so the
file also works on any web page.

    .ug-loyalty-card {
      --lc-version: 1;
      --lc-year: 2028;
      --lc-slots: 7;                       number of slots
      --lc-prize-slots: 4 7;               slots with a prize (never what the prize is)
      --lc-aspect: 1.419;                  width / height of the open spread
      --lc-slot-1: 7.02 17.87 16.22 32.3;  x y w h of each slot, % of the open spread
      --lc-cover: url("data:image/png;base64,...");     outside: back cover + front cover
      --lc-interior: url("data:image/png;base64,...");  inside: the slots
    }
    .ug-stamp {
      --st-version: 1;
      --st-year: 2028;
      --st-image: url("data:image/png;base64,...");
    }

The pictures are pixel art, so they are stored at one pixel per cell (a few KB) and
drawn with image-rendering: pixelated.
"""
import base64
import io

from PIL import Image, ImageChops

from pixel import col

VERSION = 1


def hexc(c):
    return '#{:02X}{:02X}{:02X}'.format(*col(c))


def shrink(path):
    """The smallest copy of a pixel-art PNG that scales back up to the same pixels."""
    img = Image.open(path).convert('RGBA')
    w, h = img.size
    for f in range(min(w, h, 32), 1, -1):
        if w % f or h % f:
            continue
        small = img.resize((w // f, h // f), Image.NEAREST)
        if not ImageChops.difference(small.resize((w, h), Image.NEAREST), img).getbbox():
            return small
    return img


def data_url(path):
    buf = io.BytesIO()
    shrink(path).save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def _header(title, what):
    safe = title.replace('*/', '')
    return (f'/*\n * {safe}\n * {what} made with the loyalty-card-art skill (ug-skills, plugin ug-loyalty-card).\n'
            ' * Upload it in the admin panel when you create the loyalty card. Do not edit by hand:\n'
            ' * change art.json and run `art.py deliver` again.\n */\n')


def loyalty_card_css(cfg, title, cover, interior, layout, path):
    w, h = Image.open(cover).size
    lines = [
        '.ug-loyalty-card {',
        f'  --lc-version: {VERSION};',
        f"  --lc-year: {cfg['year']};",
        f"  --lc-slots: {cfg['slots']};",
        f"  --lc-prize-slots: {' '.join(str(s) for s in cfg['prizeSlots']) or 'none'};",
        f"  --lc-aspect: {layout['aspect']};",
    ]
    for i, box in enumerate(layout['slots'], 1):
        lines.append(f"  --lc-slot-{i}: {' '.join(str(v) for v in box)};")
    lines += [
        f'  --lc-cover: url("{data_url(cover)}");',
        f'  --lc-interior: url("{data_url(interior)}");',
        f'  aspect-ratio: {w} / {h};',
        '  background: var(--lc-cover) center / 100% 100% no-repeat;',
        '  image-rendering: pixelated;',
        '}',
        '.ug-loyalty-card.is-inside { background-image: var(--lc-interior); }',
        '',
    ]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(_header(title, 'Loyalty card style') + '\n'.join(lines))
    return path


def stamp_css(cfg, title, stamp, path):
    w, h = Image.open(stamp).size
    lines = [
        '.ug-stamp {',
        f'  --st-version: {VERSION};',
        f"  --st-year: {cfg['year']};",
        f'  --st-image: url("{data_url(stamp)}");',
        f'  aspect-ratio: {w} / {h};',
        '  background: var(--st-image) center / contain no-repeat;',
        '  image-rendering: pixelated;',
        '}',
        '',
    ]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(_header(title, 'Stamp style') + '\n'.join(lines))
    return path
