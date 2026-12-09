"""Print-ready PDFs at true size (300 dpi) from the PNGs art.py draws.

- Loyalty card, A5: 2 pages of 210x148 mm (outside, inside) for a print shop.
- Loyalty card, A4: 2 loyalty cards per A4 sheet, cut across the middle; page 1 outside,
  page 2 inside, print double-sided flipping on the long edge.
- Stickers, A4: as many stickers as fit, at true size, with their die-cut line.
"""
import zlib

from PIL import Image, ImageDraw

DPI = 300


def mm(v):
    return round(v / 25.4 * DPI)


A4 = (mm(210), mm(297))
A5_LANDSCAPE = (mm(210), mm(148))
MARK = (150, 150, 150)


def _rgb(path):
    im = Image.open(path).convert('RGBA')
    bg = Image.new('RGB', im.size, 'white')
    bg.paste(im, mask=im.split()[3])
    return bg


def _centered(page_size, im):
    page = Image.new('RGB', page_size, 'white')
    page.paste(im, ((page_size[0] - im.width) // 2, (page_size[1] - im.height) // 2))
    return page


def _save(pages, out, title):
    """A minimal PDF: one lossless (Flate) RGB image per page, at 300 dpi.
    Pillow's own PDF writer stores RGB as JPEG, which blurs pixel art."""
    objs = []

    def add(body):
        objs.append(body)
        return len(objs)

    def esc(t):
        return t.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').encode('latin-1', 'replace')

    catalog = add(None)
    pages_id = add(None)
    kids = []
    for im in pages:
        w_pt, h_pt = im.width * 72 / DPI, im.height * 72 / DPI
        data = zlib.compress(im.convert('RGB').tobytes(), 9)
        img = add(b'<< /Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace /DeviceRGB '
                  b'/BitsPerComponent 8 /Filter /FlateDecode /Length %d >>\nstream\n' % (im.width, im.height, len(data))
                  + data + b'\nendstream')
        content = b'q %.4f 0 0 %.4f 0 0 cm /Im0 Do Q' % (w_pt, h_pt)
        cs = add(b'<< /Length %d >>\nstream\n' % len(content) + content + b'\nendstream')
        kids.append(add(b'<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %.4f %.4f] '
                        b'/Resources << /XObject << /Im0 %d 0 R >> >> /Contents %d 0 R >>'
                        % (pages_id, w_pt, h_pt, img, cs)))
    objs[catalog - 1] = b'<< /Type /Catalog /Pages %d 0 R >>' % pages_id
    objs[pages_id - 1] = b'<< /Type /Pages /Kids [%s] /Count %d >>' % (
        b' '.join(b'%d 0 R' % k for k in kids), len(kids))
    info = add(b'<< /Title (' + esc(title) + b') /Producer (ug-loyalty-card loyalty-card-art) >>')

    buf = bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')
    offsets = []
    for i, body in enumerate(objs, 1):
        offsets.append(len(buf))
        buf += b'%d 0 obj\n' % i + body + b'\nendobj\n'
    xref = len(buf)
    buf += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objs) + 1)
    for o in offsets:
        buf += b'%010d 00000 n \n' % o
    buf += b'trailer\n<< /Size %d /Root %d 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (
        len(objs) + 1, catalog, info, xref)
    with open(out, 'wb') as f:
        f.write(buf)
    return out


def loyalty_card_a5(exterior, interior, out, title='Loyalty Card'):
    pages = [_centered(A5_LANDSCAPE, _rgb(p)) for p in (exterior, interior)]
    return _save(pages, out, title)


def loyalty_card_a4(exterior, interior, out, title='Loyalty Card'):
    pages = []
    for p in (exterior, interior):
        im = _rgb(p)
        page = Image.new('RGB', A4, 'white')
        x = (A4[0] - im.width) // 2
        half = A4[1] // 2
        for top in (half - im.height - 2, half + 2):
            page.paste(im, (x, top))
        d = ImageDraw.Draw(page)
        # Cut marks in the margins, across the middle
        for y in (half,):
            d.line([(0, y), (x - mm(1), y)], fill=MARK, width=2)
            d.line([(x + im.width + mm(1), y), (A4[0], y)], fill=MARK, width=2)
        pages.append(page)
    return _save(pages, out, title)


def sticker_sheet(sticker, out, title='Stickers', margin_mm=10, gap_mm=4):
    im = _rgb(sticker)
    m, g = mm(margin_mm), mm(gap_mm)
    cols = max(1, (A4[0] - 2 * m + g) // (im.width + g))
    rows = max(1, (A4[1] - 2 * m + g) // (im.height + g))
    page = Image.new('RGB', A4, 'white')
    x0 = (A4[0] - (cols * im.width + (cols - 1) * g)) // 2
    y0 = (A4[1] - (rows * im.height + (rows - 1) * g)) // 2
    for r in range(rows):
        for c in range(cols):
            page.paste(im, (x0 + c * (im.width + g), y0 + r * (im.height + g)))
    _save([page], out, title)
    return out, cols * rows, (round(im.width / DPI * 25.4, 1), round(im.height / DPI * 25.4, 1))


def proof(exterior, interior, stamp, out, title='Loyalty Card'):
    """One PDF to look at (and send round): the loyalty card outside (back and front
    cover), inside, and the stamp, each on an A5 landscape page at true size."""
    pages = [_centered(A5_LANDSCAPE, _rgb(p)) for p in (exterior, interior)]
    pages.append(_centered(A5_LANDSCAPE, _rgb(stamp)))
    return _save(pages, out, title)
