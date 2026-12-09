# ug-skills

[Claude Code](https://claude.com/claude-code) skills for running a tech user group,
from [AWS User Group Málaga](https://github.com/aws-ug-malaga). *[Leer en español](README.es.md).*

| Plugin | What it does |
| --- | --- |
| [`ug-mascot`](plugins/ug-mascot) | Design a pixel-art mascot for your group and generate merch-ready files: poses, avatar, die-cut stickers, sticker sheet, t-shirt print. By Hugo ([hugojm](https://github.com/hugojm)); Boqui, our mascot, came from it. |
| [`ug-loyalty-card`](plugins/ug-loyalty-card) | By Fer ([makinaone](https://github.com/makinaone)). The points sticker (espeto, stamp, sello... any name, any picture) and the yearly loyalty card: print-ready PNGs plus the images and slot layout the [ug-platform](https://github.com/aws-ug-malaga/ug-platform) app uses for its 3D loyalty card. Uses your ug-mascot spec as is. |

## Install

```text
/plugin marketplace add aws-ug-malaga/ug-skills
/plugin install ug-mascot@ug-skills
/plugin install ug-loyalty-card@ug-skills
```

Then ask Claude things like *"make a mascot for our user group"* or *"make next
year's loyalty card in lilac, with 9 slots"*. Both skills need Python 3 and Pillow
(`pip install pillow`).

## Layout

```text
.claude-plugin/marketplace.json     the marketplace: lists every plugin
plugins/<plugin>/
  .claude-plugin/plugin.json
  skills/<skill>/SKILL.md           instructions Claude follows
  skills/<skill>/scripts/           the code the skill runs
  skills/<skill>/examples/          ready-made configs
```

To add a skill, add a plugin folder like the ones above and list it in
`marketplace.json`. CI runs each skill's checks.

## Licences

- `ug-loyalty-card`, by Fer ([makinaone](https://github.com/makinaone)): code Apache-2.0 ([LICENSE](LICENSE)); Málaga's example art
  CC BY-NC-SA 4.0 ([plugins/ug-loyalty-card/LICENSE-ART](plugins/ug-loyalty-card/LICENSE-ART.md)).
- `ug-mascot`, by Hugo ([hugojm](https://github.com/hugojm)): code MIT
  ([LICENSE](plugins/ug-mascot/LICENSE)), art including Boqui CC BY 4.0
  ([LICENSE-ART.md](plugins/ug-mascot/LICENSE-ART.md)).
