# papirus-cromaleta

Two icon themes for Linux folders, built from [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme):

- **Papirus-Tabler**: the Papirus folder with a [Tabler](https://github.com/tabler/tabler-icons) symbol on its front instead of Papirus' small glyph (60 icons: `folder-documents`, `folder-music`, `user-home`...).
- **Papirus-Cromaleta**: inherits Papirus-Tabler and draws the same folders as the designs of [Cromaleta](https://github.com/sleepyyhctrr/cromaleta)'s [community packs](https://sleepyyhctrr.github.io/cromaleta/packs/) (briefcase, camera, vinyl...), plus `folder-3d` and `folder-unity`.

Cromaleta is a Windows app; only its pictures and symbol data are used here.

## Use

Needs Python 3 and Papirus-Dark in `/usr/share/icons`.

```
./generate.py                    # writes ~/.local/share/icons/Papirus-Tabler and Papirus-Cromaleta
./generate.py --color green      # another Papirus folder colour
./generate.py --out DIR/Papirus-Tabler
```

Then choose the theme in your desktop's settings. Which name gets which symbol or design is `MAP` and `DESIGNS` in `generate.py`; `designs/` holds the PNGs.

Names a file manager has to ask for (`folder-code` for a folder called `src`...) are up to the file manager; themes that do not draw one fall back to the plain folder.

## Credits and licences

- Tabler Icons, MIT, Copyright (c) 2020-2026 Paweł Kuna. Symbol paths come from Cromaleta's `Tabler.txt` (`tabler.txt`). See `LICENSE-TABLER.md`.
- Designs in `designs/`: preview images of Cromaleta's community packs, MIT, Copyright (c) 2026 Cromaleta contributors. See `LICENSE-CROMALETA`.
- Papirus is GPL-3.0 and is not included: the themes only inherit from it.
- `generate.py` and this README have no licence of their own yet.
