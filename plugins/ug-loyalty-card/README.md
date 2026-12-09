# ug-loyalty-card

**A yearly points loyalty card for your tech user group: the sticker people collect, the paper loyalty card they stick it in, and the same art for the app's 3D loyalty card.**

An agent skill (Claude Code plugin) from AWS User Group Málaga, made for our **Cartilla de Espetos**: come to a meetup, get an *espeto* sticker, fill the slots, and some slots hide a prize. By Fer ([makinaone](https://github.com/makinaone)).

<p align="center"><img src="docs/malaga-espeto.png" height="150" alt="Espeto 2027 sticker">&nbsp;&nbsp;&nbsp;<img src="docs/example-stamp.png" height="110" alt="Stamp 2027 sticker of another group"></p>

You tell your agent *"make next year's loyalty card, in lilac"* or *"a stamp loyalty card for our group, with our mascot and 9 slots"*. It asks what it can't infer (the point's name and picture, the mascot, the texts, how many slots and which hide a prize), writes one config file and renders:

| Output | |
|---|---|
| The points sticker, die-cut line included | <img src="docs/malaga-espeto.png" height="64"> <img src="docs/example-stamp.png" height="48"> |
| Loyalty card outside: back cover + front cover, A5 landscape at 300 dpi, folds to A6 | [Málaga](docs/malaga-exterior.png) · [another group](docs/example-exterior.png) |
| Loyalty card inside: the slots, prize slots marked with a gift | [7 slots](docs/malaga-interior.png) · [9 slots](docs/example-9-slots.png) |
| Slot layout (`*_layout.json`) for the app's 3D loyalty card | [see it in 3D](docs/loyalty-card-3d.png) |
| Print-ready PDFs at true size, lossless: loyalty card A5 (print shop), loyalty card A4 2-up, A4 sticker sheet with cut line | `art.py print` |

<p align="center"><img src="docs/malaga-exterior.png" width="640" alt="Cartilla de Espetos 2027, outside"></p>

The same images go to the printer and to the app, so the paper loyalty card and the one members open in [ug-platform](https://github.com/aws-ug-malaga/ug-platform) always match.

<p align="center"><img src="docs/loyalty-card-3d.png" width="480" alt="The loyalty card open in the app, in 3D"></p>

Everything is configurable: the point (espeto, stamp, sello, churro, pin... any name, any picture), the mascot (a [ug-mascot](../ug-mascot) spec used as is, or any image), the year and its colour, every text, the number of slots (up to 16) and the prize slots. Texts come in Spanish and English by default. **It never writes what the prize is**, only that there is one.

The generator is Python 3 + Pillow.

## It starts from your ug-mascot mascot

ug-loyalty-card is the second step after **[ug-mascot](../ug-mascot)**: first you design your group's mascot with ug-mascot, then ug-loyalty-card puts it on the loyalty card cover, the back cover and, if you want, on the sticker. The mascot spec that ug-mascot writes (`<mascot>.json`, a palette plus ASCII pixel grids) is used **as is**: copy it next to your `art.json` and pick a sprite by name.

```jsonc
"mascot": { "spec": "art/boqui.json", "sprite": "happy" }   // any pose or prop of your ug-mascot spec
```

No mascot yet? Install `ug-mascot@ug-skills` and ask for one first; the agent will suggest it. You can also use any picture instead (`"mascot": { "image": "art/logo.png" }`), reduced to pixel art automatically.

## Your points, your loyalty card

Málaga collects *espetos*, but your group decides what a point is and what the loyalty card says. Tell the agent these things (it asks for whatever is missing):

| What | Examples | In `art.json` |
| --- | --- | --- |
| **Name of the point**, singular and plural | espeto / espetos, stamp / stamps, naranja / naranjas, pin / pins | `point` |
| **What the point looks like** | a pose or prop of your ug-mascot spec · any PNG/JPG/WEBP · items on a skewer, Málaga style | `stamp` |
| **Sticker style** | `badge`: your picture with a year ribbon · `skewer`: N items on a skewer with a year flag | `stamp.style` |
| **Loyalty card name and texts** | "CARTILLA DE NARANJAS", the slogan, the 4 steps of the back cover, the note, inside titles | `texts` |
| **Language** | Spanish or English defaults for every text you don't write | `locale` |
| **Slots and prize slots** | 7 slots, prizes at 4 and 7 (never *what* the prize is) | `slots`, `prizeSlots` |
| **Year and its colour** | 2028 in lilac (change it every year) | `--year`, `--year-color` |

For example, a message like this is enough:

> We're the Serverless Valencia meetup. Points are **naranjas** (one naranja, two naranjas): use `art/naranja.png` as the sticker, in the badge style, with our mascot Tara from `art/tara.json` on the cover. The loyalty card is called **"CARTILLA DE NARANJAS"**, the slogan is **"SIN SERVIDOR, CON AZAHAR"**, in Spanish, 8 slots with prizes at 4 and 8, year 2027 in orange.

And it becomes this `art.json`:

```jsonc
{
  "locale": "es",
  "group": "SERVERLESS VALENCIA",
  "groupShort": "SLS VALENCIA",
  "point": { "singular": "naranja", "plural": "naranjas" },
  "slots": 8,
  "prizeSlots": [4, 8],
  "year": 2027,
  "yearColor": "O",
  "mascot": { "spec": "art/tara.json", "sprite": "base" },
  "stamp": { "style": "badge", "image": { "image": "art/naranja.png" } },
  "texts": {
    "coverTitle": "CARTILLA",
    "coverSubtitle": "DE {POINTS}",
    "slogan": "SIN SERVIDOR, CON AZAHAR"
  }
}
```

Which gives (the orange is a 32×32 PNG, Tara is the cloud of `examples/example`):

<p align="center"><img src="docs/custom-stamp.png" height="140" alt="Naranja 2027 sticker">&nbsp;&nbsp;&nbsp;<img src="docs/custom-exterior.png" width="520" alt="Cartilla de naranjas, outside"></p>

`{GROUP}`, `{GROUPSHORT}`, `{POINT}`, `{POINTS}` and `{YEAR}` work in every text, so the defaults already say "pega tu naranja en una casilla libre". Every text key is listed in [`SKILL.md`](skills/loyalty-card-art/SKILL.md#2-edit-artjson). The pixel font is upper case and covers Spanish accents, Ñ, Ü, ¡ and ¿.

## Install

### As a Claude Code plugin (recommended)
```
/plugin marketplace add aws-ug-malaga/ug-skills
/plugin install ug-loyalty-card@ug-skills
```

Install `ug-mascot@ug-skills` too if your group doesn't have a mascot yet.

### As a plain skill (Claude Code or any agent that reads `SKILL.md`)
```bash
git clone https://github.com/aws-ug-malaga/ug-skills /tmp/ug-skills
cp -r /tmp/ug-skills/plugins/ug-loyalty-card/skills/loyalty-card-art ~/.claude/skills/
pip install pillow
```

### On claude.ai
Zip the `skills/loyalty-card-art` folder and upload it under **Settings → Capabilities → Skills**.

## Use it
Ask your agent:

> Make the 2028 loyalty card and espeto, in lilac.

> A Community Day loyalty card in blue, same slots.

> Our group is the Serverless meetup in Valencia, the points are oranges and here's our mascot.

It follows the workflow in [`SKILL.md`](skills/loyalty-card-art/SKILL.md): ask → edit `art.json` → check → build → look at every PNG → deliver a PDF, the two CSS styles and a preview page → print.

You can also run the generator yourself:

```bash
cd skills/loyalty-card-art
pip install -r scripts/requirements.txt
python3 scripts/art.py check examples/malaga/art.json
python3 scripts/art.py build examples/malaga/art.json --year 2028 --year-color L --out out/
python3 scripts/art.py build examples/example/art.json --set slots=9 --set 'prizeSlots=[5,9]' --out out/
python3 scripts/art.py print examples/malaga/art.json --year 2027 --out print/   # + PDFs to print
python3 scripts/art.py deliver examples/malaga/art.json --year 2028 --year-color L --out out/   # PDF + CSS + preview
```

`deliver` writes a 3-page PDF (outside, inside, stamp), a self-contained preview page with the 3D loyalty card, and two small CSS files, for example `cartilla_2028.css` (the loyalty card: outside, inside and where each slot is) and `espeto_2028.css` (the stamp). The pictures go inside, so these two files are all the [ug-platform](https://github.com/aws-ug-malaga/ug-platform) admin panel needs: upload them when you create the loyalty card and the app shows it with that look, no redeploy.

A loyalty card is one small JSON file:

```jsonc
{
  "locale": "es",
  "group": "AWS USER GROUP MÁLAGA",
  "groupShort": "AWS UG MÁLAGA",
  "point": { "singular": "espeto", "plural": "espetos" },
  "slots": 7,
  "prizeSlots": [4, 7],
  "yearColor": "O",
  "mascot": { "spec": "art/sprites.json", "sprite": "boqui", "scale": 4, "outline": "F" },
  "stamp": { "style": "skewer", "item": { "spec": "art/sprites.json", "sprite": "sardina" }, "count": 4 },
  "texts": { "slogan": "SÉ COMO BOQUI" }
}
```

Two ready-made examples: [`examples/malaga`](skills/loyalty-card-art/examples/malaga) (Spanish, sardines on a skewer, Boqui) and [`examples/example`](skills/loyalty-card-art/examples/example) (English, a badge with a cloud mascot). `scripts/test_art.py` checks both and makes sure Málaga's art still comes out pixel for pixel.

## What we learned
- **Change the year colour every year.** Stickers from different seasons then never get mixed up at the registration desk.
- **Never print the prize.** "Some slots hide a prize" keeps people coming, and you can change the prize without reprinting.
- Iterate on `art.json`, not on the PNGs: next year is one command.
- No vendor logos in the art. Name your group in text.

## Show us yours
Made a loyalty card for your group? Open an issue or a PR adding it to `examples/`. 🐟

## Licence
- Code: [Apache-2.0](LICENSE)
- Málaga's espetos and loyalty card designs: [CC BY-NC-SA 4.0](LICENSE-ART.md). Boqui comes from [ug-mascot](../ug-mascot) by Hugo ([hugojm](https://github.com/hugojm)), CC BY 4.0.
- Loyalty cards and stickers you create with this tool are yours.

AWS and related marks are trademarks of Amazon.com, Inc. or its affiliates. AWS User Group Málaga is an independent community group.
