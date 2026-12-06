"""Regression test: every example's art.json must pass `check`, and Málaga's art
must come out of art.py pixel for pixel (examples/malaga/expected/).

    python3 scripts/test_art.py
"""
import glob
import os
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
        for name in ('espeto_2027.png', 'pasaporte_2027_exterior.png', 'pasaporte_2027_interior.png'):
            a = Image.open(os.path.join(out, name)).convert('RGB')
            b = Image.open(os.path.join(malaga, 'expected', name)).convert('RGB')
            if a.size != b.size or ImageChops.difference(a, b).getbbox():
                sys.exit(f'FAIL: {name} differs from examples/malaga/expected/{name}')
            print('same pixels:', name)


if __name__ == '__main__':
    main()
