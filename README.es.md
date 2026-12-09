# ug-skills

Skills de [Claude Code](https://claude.com/claude-code) para llevar un user group
técnico, del [AWS User Group Málaga](https://github.com/aws-ug-malaga). *[Read in English](README.md).*

| Plugin | Qué hace |
| --- | --- |
| [`ug-mascot`](plugins/ug-mascot) | Diseña la mascota pixel art del grupo y genera archivos listos para merch: poses, avatar, pegatinas troqueladas, hoja de pegatinas, estampado de camiseta. De Hugo ([hugojm](https://github.com/hugojm)); de ahí salió Boqui. |
| [`ug-loyalty-card`](plugins/ug-loyalty-card) | De Fer ([makinaone](https://github.com/makinaone)). La pegatina de puntos (espeto, sello... cualquier nombre e imagen) y la cartilla anual: PNG para imprimir y las imágenes y casillas que usa la cartilla 3D de la app de [ug-platform](https://github.com/aws-ug-malaga/ug-platform). Usa tal cual el spec de ug-mascot. |

## Instalar

```text
/plugin marketplace add aws-ug-malaga/ug-skills
/plugin install ug-mascot@ug-skills
/plugin install ug-loyalty-card@ug-skills
```

Luego pídele a Claude cosas como *"hazme una mascota para el user group"* o
*"hazme la cartilla del año que viene en lila, con 9 casillas"*. Las dos skills
necesitan Python 3 y Pillow (`pip install pillow`).

## Estructura

```text
.claude-plugin/marketplace.json     el marketplace: lista todos los plugins
plugins/<plugin>/
  .claude-plugin/plugin.json
  skills/<skill>/SKILL.md           instrucciones que sigue Claude
  skills/<skill>/scripts/           el código que ejecuta la skill
  skills/<skill>/examples/          configuraciones de ejemplo
```

Para añadir una skill, crea una carpeta de plugin como estas y añádela a
`marketplace.json`. La CI ejecuta las comprobaciones de cada skill.

## Licencias

- `ug-loyalty-card`, de Fer ([makinaone](https://github.com/makinaone)): código Apache-2.0 ([LICENSE](LICENSE)); arte de ejemplo de Málaga
  CC BY-NC-SA 4.0 ([plugins/ug-loyalty-card/LICENSE-ART](plugins/ug-loyalty-card/LICENSE-ART.md)).
- `ug-mascot`, de Hugo ([hugojm](https://github.com/hugojm)): código MIT
  ([LICENSE](plugins/ug-mascot/LICENSE)), arte (Boqui incluido) CC BY 4.0
  ([LICENSE-ART.md](plugins/ug-mascot/LICENSE-ART.md)).
