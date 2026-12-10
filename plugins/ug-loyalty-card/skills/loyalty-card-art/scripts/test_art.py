"""Regression test: every example's art.json must pass `check`, Málaga's art
must come out of art.py pixel for pixel (examples/malaga/expected/), and the CSS
styles for the admin panel must hold the same pixels and slot layout.

    python3 scripts/test_art.py
"""
import base64
import glob
import io
import json
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # the skill folder
ART = os.path.join(HERE, 'art.py')


def run(*args):
    subprocess.run([sys.executable, ART, *args], check=True, capture_output=True, text=True)


def main():
    for cfg in sorted(glob.glob(os.path.join(ROOT, 'examples', '*', 'art.json'))):
        run('check', cfg)
        print('check ok:', os.path.relpath(cfg, ROOT))

    malaga = os.path.join(ROOT, 'examples', 'malaga')
    with tempfile.TemporaryDirectory() as out:
        run('build', os.path.join(malaga, 'art.json'), '--year', '2027', '--year-color', 'O', '--out', out)
        for name in ('espeto_2027.png', 'cartilla_2027_exterior.png', 'cartilla_2027_interior.png'):
            a = Image.open(os.path.join(out, name)).convert('RGB')
            b = Image.open(os.path.join(malaga, 'expected', name)).convert('RGB')
            if a.size != b.size or ImageChops.difference(a, b).getbbox():
                sys.exit(f'FAIL: {name} differs from examples/malaga/expected/{name}')
            print('same pixels:', name)

    with tempfile.TemporaryDirectory() as out:
        run('print', os.path.join(malaga, 'art.json'), '--year', '2027', '--year-color', 'O', '--out', out)
        for name in ('cartilla_2027_A5.pdf', 'cartilla_2027_A4.pdf', 'espeto_2027_A4.pdf'):
            with open(os.path.join(out, name), 'rb') as f:
                data = f.read()
            if not data.startswith(b'%PDF-') or b'/FlateDecode' not in data or b'/DCTDecode' in data:
                sys.exit(f'FAIL: {name} is not a lossless PDF')
            print('pdf ok:', name)

    with tempfile.TemporaryDirectory() as out:
        run('css', os.path.join(malaga, 'art.json'), '--year', '2027', '--year-color', 'O', '--out', out)
        card = open(os.path.join(out, 'cartilla_2027.css'), encoding='utf-8').read()
        stamp = open(os.path.join(out, 'espeto_2027.css'), encoding='utf-8').read()
        props = dict(re.findall(r'^\s*(--[a-z0-9-]+):\s*(.+?);\s*$', card + stamp, re.M))
        for var, name in (('--lc-cover', 'cartilla_2027_exterior.png'), ('--lc-interior', 'cartilla_2027_interior.png'),
                          ('--st-image', 'espeto_2027.png')):
            data = re.match(r'url\("data:image/png;base64,([A-Za-z0-9+/=]+)"\)', props[var])
            if not data:
                sys.exit(f'FAIL: {var} is not a PNG data URL')
            small = Image.open(io.BytesIO(base64.b64decode(data.group(1)))).convert('RGBA')
            want = Image.open(os.path.join(malaga, 'expected', name)).convert('RGBA')
            if ImageChops.difference(small.resize(want.size, Image.NEAREST), want).getbbox():
                sys.exit(f'FAIL: {var} does not scale back to {name}')
            print('css same pixels:', var)
        layout = json.load(open(os.path.join(out, 'cartilla_2027_layout.json')))
        slots = [[float(v) for v in props[f'--lc-slot-{i}'].split()] for i in range(1, int(props['--lc-slots']) + 1)]
        if slots != layout['slots'] or props['--lc-prize-slots'] != '4 7' or float(props['--lc-aspect']) != layout['aspect']:
            sys.exit('FAIL: the slot layout in the CSS does not match the layout JSON')
        print('css layout ok')

        # prizeInfoBox=false: no extra cell, the slots alone are split between the pages (12 -> 6 + 6).
        nobox = os.path.join(out, 'nobox')
        run('css', os.path.join(malaga, 'art.json'), '--year', '2027', '--set', 'slots=12',
            '--set', 'prizeInfoBox=false', '--out', nobox)
        nb = json.load(open(os.path.join(nobox, 'cartilla_2027_layout.json')))
        left = sum(1 for x, _, _, _ in nb['slots'] if x < 50)
        if len(nb['slots']) != 12 or left != 6:
            sys.exit(f'FAIL: prizeInfoBox=false should give 12 slots split 6 + 6, got {len(nb["slots"])} ({left} left)')
        print('prizeInfoBox=false ok: 12 slots, 6 + 6')

    with tempfile.TemporaryDirectory() as out:
        run('deliver', os.path.join(malaga, 'art.json'), '--year', '2027', '--year-color', 'O', '--out', out)
        with open(os.path.join(out, 'cartilla_2027.pdf'), 'rb') as f:
            data = f.read()
        if not data.startswith(b'%PDF-') or data.count(b'/Type /Page ') != 3:
            sys.exit('FAIL: the delivery PDF must have 3 pages (outside, inside, stamp)')
        page = open(os.path.join(out, 'cartilla_2027_preview.html'), encoding='utf-8').read()
        if '--lc-cover' not in page or '--st-image' not in page or 'http' in page.replace('http://www.w3.org', ''):
            sys.exit('FAIL: the preview page must embed both styles and load nothing from the web')
        for name in ('cartilla_2027.css', 'espeto_2027.css'):
            if not os.path.exists(os.path.join(out, name)):
                sys.exit(f'FAIL: deliver did not write {name}')
        print('deliver ok: pdf, css, preview')


if __name__ == '__main__':
    main()
