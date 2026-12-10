---
name: loyalty-card-art
description: Create a user group's points sticker (espeto, stamp, sello... any name and any picture) and its loyalty card, both the printable paper version and the CSS styles the app's admin panel takes for the 3D loyalty card, with this skill's scripts/art.py. Use when someone wants the loyalty card or sticker for a new year, a special loyalty card (Community Day...), a new group, a different point name or picture, their mascot on it, or any text changed. Uses the mascot made with the ug-mascot skill.
---

# Loyalty card and points art

Every group's loyalty card art comes from one file, `groups/<group>/art.json` in the
user's project (for example the `ug-platform` monorepo), and one script,
`scripts/art.py` in this skill's folder (Python 3 + Pillow). Below, `ART` means the
absolute path of that script and `SKILL` the skill's folder. Ready-made examples:
`SKILL/examples/malaga/` (Spanish, skewer style) and `SKILL/examples/example/`
(English, badge style). The script draws pixel art
on a grid and writes three things into `groups/<group>/assets/`:

| File | What |
| --- | --- |
| `<point>_<year>.png` | The points sticker, die-cut line included (Málaga: `espeto_2027.png`) |
| `<loyalty_card>_<year>_exterior.png` | Outside of the loyalty card, open: back cover left, front cover right. A5 landscape at 300 dpi, folds to A6 |
| `<loyalty_card>_<year>_interior.png` | Inside of the loyalty card: the slots |
| `<loyalty_card>_<year>_layout.json` | Where each slot is, for the app's 3D viewer |

**What you always hand over** (`deliver`, section 4), for every loyalty card you make:

1. **A PDF** with the loyalty card outside (back and front cover), inside, and the stamp.
2. **The two CSS styles** (loyalty card and stamp) that the admin panel takes.
3. **An artifact**: the preview page published, so they see how it will look in the app.

The same images go to the printer and to the app, so the paper loyalty card and the
one people open in the app always match.

Answer in the user's language. Málaga's organisers write in Spanish.

## 1. Find out what they want (ask only what you can't infer)

Start from what they already have: look for a ug-mascot spec (a JSON with
`palette` and `sprites`, usually from the ug-mascot skill's output) and an
existing `art.json` in the project. Then ask everything that's missing **in one
message**, with the current value or a suggestion for each, for example:

> To make the loyalty card I need: 1) the name of the point, singular and plural
> (espeto/espetos?); 2) its picture: a sprite of your mascot, an image of yours,
> or Málaga's skewer style; 3) the mascot for the cover (I found `art/boqui.json`);
> 4) the loyalty card's name and slogan, and any other text you want to change;
> 5) language; 6) number of slots and which hide a prize; 7) year and colour.

Never ask what the prize is.

- **Which group** (`groups/<folder>`). A new group: copy `SKILL/examples/example/art.json`
  and `SKILL/examples/example/art/` to `groups/<new>/` and start from there.
- **The point**: what is it called (espeto, stamp, sello, churro, pin...), singular
  and plural, and what does it look like? Options, best first:
  1. A sprite from their **ug-mascot** spec (a pose or a prop).
  2. **Any image** they give you (PNG, JPG, WEBP). It's reduced to pixel art
     automatically: pixel art keeps its pixels, photos and drawings are reduced to
     16 colours. Put the file in `groups/<group>/art/`.
  3. Málaga's style: items on a skewer (`"style": "skewer"`) with any item sprite.
- **The mascot**: normally from the group's ug-mascot spec (the ug-mascot plugin
  in the same marketplace, where Boqui came from). Copy the spec to
  `groups/<group>/art/` and use it as is: `"mascot": {"spec": "art/<mascot>.json",
  "sprite": "<pose>"}`. If they don't have one yet, suggest making it with
  ug-mascot first, or use any image.
- **Year and year colour**: the year colour changes every year so stickers from
  different seasons don't mix. Palette keys: `O` orange, `L` lilac, `R` red,
  `B` sky blue, `Y` yellow, `N` navy, `S` slate, or any `#RRGGBB`.
- **Texts**: loyalty card name, subtitle, slogan, steps, back note, inside titles...
  Every text can change. Defaults exist in Spanish (`locale: "es"`) and English
  (`"en"`) and use the group name and the point name.
- **Slots and prizes**: how many slots (up to 16) and which ones hide a prize.
  **Never write what the prize is**, only that there is one. This is a rule of the
  project: prizes are set in the admin panel and stay secret.

## 2. Edit art.json

```jsonc
{
  "locale": "es",                          // es | en: default texts and file names
  "group": "AWS USER GROUP MÁLAGA",        // {GROUP} in texts
  "groupShort": "AWS UG MÁLAGA",           // {GROUPSHORT}
  "point": { "singular": "espeto", "plural": "espetos" },  // {POINT} {POINTS}
  "slots": 7,
  "prizeSlots": [4, 7],
  "prizeInfoBox": true,                    // false: no extra "there is a prize" cell after the slots
  "year": 2027,                            // {YEAR}; usually passed with --year
  "yearColor": "O",
  "mascot": { "spec": "art/mascot.json", "sprite": "base", "outline": "#FFFFFF" },
  //   or  { "image": "art/mascot.png" }; optional "scale" (cells per pixel on the cover)
  "clouds": true,                          // little clouds on the cover
  "stamp": { "style": "badge", "image": { "spec": "art/mascot.json", "sprite": "happy" } },
  //   badge: any picture with a year ribbon. "image": { "image": "art/point.png" } for a file.
  //   skewer: { "style": "skewer", "item": { "spec": ..., "sprite": "sardina" }, "count": 4 }
  //   "label": "CD27" replaces the year on the sticker (special loyalty cards)
  "colors": { "cover": "N", "accent": "L" },   // see COLORS in art.py for every key
  "texts": { "coverTitle": "CARTILLA", "coverSubtitle": "DE {POINTS}", "slogan": "SÉ COMO BOQUI" }
}
```

Texts: a string is wrapped automatically; a list of strings is used line by line
(use it when the wrapping matters). Every key is in `TEXTS` in `art.py`:
`coverTop`, `coverTitle`, `coverSubtitle`, `holder`, `slogan`, `backTitle`,
`steps` (4), `backNote`, `insideLeftTitle`, `insideLeftSub`, `insideLeftFooter`,
`insideRightTitle`, `insideRightSub`, `insideRightFooter`, `slotLabel`,
`prizeBox`, `prizeBoxSub`. The pixel font is upper case only and covers A–Z,
0–9, Spanish accents, Ñ, Ü, ¡¿ and common punctuation. `check` tells you about
anything else.

A ug-mascot spec can be used as is: copy their `<mascot>.json` into
`groups/<group>/art/`. Any sprite in it (poses, props) can be the mascot or the point.

## 3. Check, build, look

```bash
pip install -r SKILL/scripts/requirements.txt   # once
python3 ART check groups/<group>/art.json
python3 ART build groups/<group>/art.json --year 2028 --year-color L
```

For a one-off change without editing the file: `--set slogan="..."`,
`--set slots=9 --set 'prizeSlots=[5,9]'`.

A **special loyalty card** (Community Day...) keeps the group's file and changes a few
things, with `--id` so the file names don't clash:

```bash
python3 ART build groups/malaga/art.json --year 2027 --id community-day \
  --year-color B --set coverSubtitle="COMMUNITY DAY"
```

Open every PNG and check before you show them:
- Titles and the year fit and read well; accents don't touch the line above.
- The sticker's die-cut line goes all the way round, with no holes.
- The right number of slots, and only the prize slots have the gift and the coloured frame.
- **No text says what the prize is.**
- On the back cover the note doesn't run into the small mascot.

Iterate on art.json, not on the PNGs.

## 4. Deliver: PDF, styles and preview (always)

When the art looks right, run `deliver` with the same options as `build`:

```bash
python3 ART deliver groups/<group>/art.json --year 2028 --year-color L
```

It writes into `groups/<group>/deliver/` (or `--out`):

| File | What |
| --- | --- |
| `<loyalty_card>_<year>.pdf` | 3 pages: outside (back and front cover), inside, stamp. To look at and send round; for the printer use `print` |
| `<loyalty_card>_<year>.css` | Loyalty card style: outside, inside, number of slots, prize slots and where each slot is (Málaga: `cartilla_2028.css`) |
| `<point>_<year>.css` | Stamp style (Málaga: `espeto_2028.css`) |
| `<loyalty_card>_<year>_preview.html` | A self-contained page with the 3D loyalty card (open it, turn it, a few example stamps) and the flat art |

Hand over all three every time:

1. Attach the PDF and the two CSS files.
2. **Publish the preview page as an artifact** (it is one HTML file with no outside
   links) and give the link. If you can't publish artifacts, attach the HTML file
   and say to open it in a browser.
3. Say in one line how to use the CSS (below).

`css` writes only the two styles, if that's all they need.

The app gets each loyalty card's look from the two CSS files. The pictures and
the slot layout go inside them, so nothing has to be deployed. Give both files to
the organiser and tell them: in the admin panel, when creating
the loyalty card, upload them in "Estilo de la cartilla" / "Estilo del <point>" (Málaga: "Estilo del espeto")
("Loyalty card style" / "Stamp style"). The panel previews the loyalty card in 3D
before saving. The slots and the prize slots come from the CSS, so a special
loyalty card can have a different number of slots. A special loyalty card works
the same way: run `deliver` with `--id community-day` and upload those files.

Only the custom properties (`--lc-*`, `--st-*`) are read, and the pictures must be
PNG `data:` URLs (the app refuses links to other sites). Don't edit the CSS by
hand: change art.json and run `deliver` again. The format is documented at the top of
`scripts/style.py`.

**Group default design** (loyalty cards created without CSS, and the website): run
`build` with `--apply groups/<group>/group.json`. It points `theme.stampImage`,
`theme.loyaltyCardCover`, `theme.loyaltyCardInterior` and `theme.loyaltyCardLayout`
to the new files and syncs `loyaltyCard.slots` and `loyaltyCard.prizeSlots`. This
needs a deploy, and changes every loyalty card that has no style of its own.

Try it without a backend:

```bash
UG_GROUP=<group> npm run dev -w app   # then open http://localhost:5173/demo
```

(In `ug-platform` the app is a service: see its README for the exact command.)
Open the loyalty card and check every stamp falls inside its slot, and run the
project's tests (they validate group.json). If you changed the scripts, run
`python3 SKILL/scripts/test_art.py`: Málaga's art must stay pixel-identical.

## 5. Print and licences

PDFs ready for the printer, at true size and lossless:

```bash
python3 ART print groups/<group>/art.json --year 2027 --out print/
```

It builds the PNGs again and writes, next to them:

| File | What | How to print |
| --- | --- | --- |
| `<loyalty_card>_<year>_A5.pdf` | 2 pages of 210×148 mm: outside, inside | For a print shop: A5, double-sided, flip on the **short** edge, fold in half |
| `<loyalty_card>_<year>_A4.pdf` | 2 loyalty cards per A4 sheet: page 1 outside, page 2 inside | Double-sided, flip on the **long** edge, cut across the middle (marks in the margins). The art goes to the edge: on a printer with margins, ask for borderless or use the A5 file |
| `<point>_<year>_A4.pdf` | A sheet of stickers at true size with their die-cut line (Málaga: 9 espetos of 53×75 mm) | Sticker paper or a die-cut service; cut along the light line |

Don't put the print/ folder in the app's `assets/` (it would be uploaded to the website).

- Print at 100% ("actual size"), never "fit to page". The loyalty card is A5
  landscape, both sides, folded to A6.
- Málaga's art (`examples/malaga/`) is CC BY-NC-SA 4.0 (see LICENSE-ART.md in this
  plugin). Boqui comes from ug-mascot (CC BY 4.0, credit hugojm/ug-mascot). Another group's
  art is theirs: ask which licence they want and write it in their group README.
- Don't put third-party logos (AWS logo, service icons) in the art. Name the group in text.
