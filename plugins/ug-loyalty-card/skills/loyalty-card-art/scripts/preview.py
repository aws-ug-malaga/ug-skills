"""A self-contained HTML page that shows how the loyalty card will look in the app:
the 3D loyalty card (open it, turn it, stamps stuck in their slots) and the flat
art. It embeds the two CSS styles, so it is the same art the admin panel takes.
Publish it as an artifact or open it in a browser.
"""
import html

PAGE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<style>
{card_css}
{stamp_css}
:root {{ --bg: #1b2232; --ink: #f2f5f8; --muted: #9aa6b6; --accent: {accent}; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--ink); font: 16px/1.5 system-ui, sans-serif; }}
main {{ max-width: 980px; margin: 0 auto; padding: 32px 20px 64px; }}
h1 {{ margin: 0 0 4px; font-size: 28px; }}
h2 {{ font-size: 18px; margin: 48px 0 12px; color: var(--muted); font-weight: 600; }}
p.sub {{ margin: 0; color: var(--muted); }}
.stage {{ perspective: 1800px; height: min(62vw, 520px); display: grid; place-items: center; touch-action: none;
  cursor: grab; user-select: none; margin-top: 24px; }}
/* the wrapper only carries the --lc-* variables */
.ug-loyalty-card.vars {{ background: none; aspect-ratio: auto; transform-style: preserve-3d; }}
.stage:active {{ cursor: grabbing; }}
.book {{ position: relative; width: min(38vw, 340px); aspect-ratio: var(--lc-aspect-half); transform-style: preserve-3d;
  transition: transform .6s cubic-bezier(.2,.7,.2,1); }}
.book.dragging, .book.dragging .leaf {{ transition: none; }}
.leaf {{ position: absolute; inset: 0; transform-style: preserve-3d; transform-origin: left center;
  transition: transform .8s cubic-bezier(.3,.7,.2,1); }}
.leaf.cover {{ z-index: 2; }}
.leaf.cover.open {{ transform: rotateY(-180deg); }}
.face {{ position: absolute; inset: 0; backface-visibility: hidden; background-size: 200% 100%;
  background-repeat: no-repeat; image-rendering: pixelated; border-radius: 2px 6px 6px 2px;
  box-shadow: 0 18px 40px rgb(0 0 0 / .35); overflow: hidden; }}
.face.back {{ transform: rotateY(180deg); border-radius: 6px 2px 2px 6px; }}
.cover .front {{ background-image: var(--lc-cover); background-position: 100% 0; }}
.cover .back {{ background-image: var(--lc-interior); background-position: 0 0; }}
.base .front {{ background-image: var(--lc-interior); background-position: 100% 0; }}
.base .back {{ background-image: var(--lc-cover); background-position: 0 0; }}
.base {{ transform: translateZ(-1px); }}
.slot {{ position: absolute; display: grid; place-items: center; }}
.slot .ug-stamp {{ width: 92%; transform: rotate(var(--tilt)); filter: drop-shadow(0 1px 1px rgb(0 0 0 / .3)); }}
.controls {{ display: flex; gap: 8px; justify-content: center; flex-wrap: wrap; margin-top: 16px; }}
button {{ font: inherit; border: 0; padding: 8px 14px; background: var(--accent); color: #111; cursor: pointer; }}
.hint {{ text-align: center; color: var(--muted); font-size: 14px; margin-top: 8px; }}
.flat {{ display: grid; gap: 20px; }}
.flat figure {{ margin: 0; }}
.flat .ug-loyalty-card {{ width: 100%; box-shadow: 0 8px 24px rgb(0 0 0 / .3); }}
.flat .ug-stamp {{ width: 160px; }}
figcaption {{ color: var(--muted); font-size: 14px; margin-top: 6px; }}
.facts {{ display: flex; gap: 24px; flex-wrap: wrap; color: var(--muted); font-size: 14px; margin-top: 8px; }}
.facts b {{ color: var(--ink); }}
</style>
</head>
<body>
<main>
  <h1>{title}</h1>
  <p class="sub">{subtitle}</p>
  <div class="facts">{facts}</div>

  <div class="stage" id="stage" tabindex="0" aria-label="{l_hint}">
    <div class="ug-loyalty-card vars" id="vars"><div class="book" id="book">
      <div class="leaf cover" id="cover"><div class="face front"></div><div class="face back" id="pl"></div></div>
      <div class="leaf base"><div class="face front" id="pr"></div><div class="face back"></div></div>
    </div></div>
  </div>
  <div class="controls">
    <button id="open">{l_open}</button><button id="flip">{l_flip}</button><button id="reset">{l_reset}</button>
  </div>
  <p class="hint">{l_hint}</p>

  <h2>{l_flat}</h2>
  <div class="flat">
    <figure><div class="ug-loyalty-card"></div><figcaption>{l_outside}</figcaption></figure>
    <figure><div class="ug-loyalty-card is-inside"></div><figcaption>{l_inside}</figcaption></figure>
    <figure><div class="ug-stamp"></div><figcaption>{l_stamp}</figcaption></figure>
  </div>
</main>
<script>
(() => {{
  const book = document.getElementById('book');
  const css = getComputedStyle(document.getElementById('vars'));
  const v = (n) => css.getPropertyValue(n).trim();
  const aspect = parseFloat(v('--lc-aspect')) || 1.42;
  book.style.setProperty('--lc-aspect-half', String(aspect / 2));
  const slots = parseInt(v('--lc-slots'), 10) || 0;
  const filled = {filled};
  for (let n = 1; n <= Math.min(filled, slots); n++) {{
    const [x, y, w, h] = v('--lc-slot-' + n).split(/\\s+/).map(Number);
    const left = x < 50;
    const el = document.createElement('div');
    el.className = 'slot';
    Object.assign(el.style, {{ left: ((left ? x : x - 50) * 2) + '%', top: y + '%', width: (w * 2) + '%', height: h + '%' }});
    const s = document.createElement('div');
    s.className = 'ug-stamp';
    s.style.setProperty('--tilt', (((n * 37) % 11) - 5) + 'deg');
    el.appendChild(s);
    document.getElementById(left ? 'pl' : 'pr').appendChild(el);
  }}
  const cover = document.getElementById('cover');
  let open = false, rx = -12, ry = 20, drag = null;
  const draw = () => {{
    cover.classList.toggle('open', open);
    book.style.transform = `rotateX(${{rx}}deg) rotateY(${{ry}}deg) translateX(${{open ? 50 : 0}}%)`;
    document.getElementById('open').textContent = open ? {l_close_js} : {l_open_js};
  }};
  const stage = document.getElementById('stage');
  stage.addEventListener('pointerdown', (e) => {{ stage.setPointerCapture(e.pointerId); drag = {{ x: e.clientX, y: e.clientY, rx, ry, moved: false }}; }});
  stage.addEventListener('pointermove', (e) => {{
    if (!drag) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.moved && Math.hypot(dx, dy) < 6) return;
    drag.moved = true; book.classList.add('dragging');
    rx = Math.max(-70, Math.min(70, drag.rx - dy * 0.4)); ry = drag.ry + dx * 0.5; draw();
  }});
  const up = () => {{ if (drag && !drag.moved) open = !open; drag = null; book.classList.remove('dragging'); draw(); }};
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.addEventListener('keydown', (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ open = !open; draw(); e.preventDefault(); }} }});
  document.getElementById('open').onclick = () => {{ open = !open; draw(); }};
  document.getElementById('flip').onclick = () => {{ ry += 180; draw(); }};
  document.getElementById('reset').onclick = () => {{ open = false; rx = -12; ry = 20; draw(); }};
  draw();
}})();
</script>
</body>
</html>
"""

LABELS = {
    'es': dict(open='Abrir', close='Cerrar', flip='Dar la vuelta', reset='Recolocar',
               hint='Toca para abrirla. Arrastra para girarla.', flat='El arte',
               outside='Por fuera: contraportada a la izquierda, portada a la derecha',
               inside='Por dentro: las casillas', stamp='El sello', slots='casillas', prizes='premio en',
               none='ninguna', search='Vista previa de la {title}: una cartilla de sellos en pixel art que se abre y se gira en 3D, con sellos de ejemplo pegados en sus casillas. Debajo, el arte plano por fuera, por dentro y el sello.', sub='Así se verá en la app. Las {n} primeras casillas llevan un sello de ejemplo.'),
    'en': dict(open='Open', close='Close', flip='Turn over', reset='Reset',
               hint='Tap to open it. Drag to turn it.', flat='The art',
               outside='Outside: back cover left, front cover right', inside='Inside: the slots',
               stamp='The stamp', slots='slots', prizes='prize in', none='none', search='Preview of the {title}: a pixel-art stamp loyalty card you can open and turn in 3D, with example stamps stuck in its slots. Below, the flat art: outside, inside and the stamp.',
               sub='How it will look in the app. The first {n} slots have an example stamp.'),
}


def write(cfg, title, card_css_path, stamp_css_path, out, accent):
    lang = cfg.get('locale', 'es')
    lb = LABELS.get(lang, LABELS['en'])
    filled = min(3, cfg['slots'])
    with open(card_css_path, encoding='utf-8') as f:
        card_css = f.read()
    with open(stamp_css_path, encoding='utf-8') as f:
        stamp_css = f.read()
    e = html.escape
    facts = (f"<span><b>{cfg['slots']}</b> {e(lb['slots'])}</span>"
             f"<span>{e(lb['prizes'])} <b>{e(', '.join(map(str, cfg['prizeSlots'])) or lb['none'])}</b></span>"
             f"<span><b>{e(str(cfg['year']))}</b></span>")
    page = PAGE.format(
        lang=e(lang), title=e(title), search=e(lb['search'].format(title=title.capitalize())), subtitle=e(lb['sub'].format(n=filled)), facts=facts,
        card_css=card_css.replace('</', '<\\/'), stamp_css=stamp_css.replace('</', '<\\/'), accent=accent,
        filled=filled, l_open=e(lb['open']), l_flip=e(lb['flip']), l_reset=e(lb['reset']),
        l_hint=e(lb['hint']), l_flat=e(lb['flat']), l_outside=e(lb['outside']), l_inside=e(lb['inside']),
        l_stamp=e(lb['stamp']), l_open_js=repr(lb['open']), l_close_js=repr(lb['close']),
    )
    with open(out, 'w', encoding='utf-8') as f:
        f.write(page)
    return out
