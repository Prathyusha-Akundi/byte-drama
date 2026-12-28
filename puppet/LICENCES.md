# Downloaded assets

| Asset | Version | Source | Licence | Checked in | Used for |
|---|---|---|---|---|---|
| MPFB (Blender add-on) | 2.0.18 | https://extensions.blender.org/add-ons/mpfb/ | GPL-3.0-or-later (the add-on's code) | `blender_manifest.toml` in the download, and the official listing | Forearms, hands, ankles and feet |
| Cotton Jersey (2K scan) | published 2025-09 | https://polyhaven.com/a/cotton_jersey | CC0 | Poly Haven licence page (https://polyhaven.com/license) | Kurta and trouser cotton |
| Stretch Poplin (2K scan) | Poly Haven | https://polyhaven.com/a/stretch_poplin | CC0 | Poly Haven licence page (https://polyhaven.com/license) | Dupatta cotton |

The unmodified MPFB download, which includes its source code, is kept in `mpfb/mpfb-2.0.18.zip` under its own GPL-3.0-or-later licence (https://www.gnu.org/licenses/gpl-3.0.html).

SHA-256 of the MPFB zip: `c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad`

| Part of MPFB we use | Licence | Where it says so |
|---|---|---|
| Base body mesh (hm08) | CC0 since September 2020 | Header of the .obj file in `data/3dobjs` |
| Hand and foot joints and weights (`game_engine` rig) | Weights: CC0. Joint file: not stated | `weights.game_engine.json` in `data/rigs/standard`; confirm the joint file with the sliders below |
| Body-shape sliders (`data/targets`) | Not stated in the files | Confirm on the MakeHuman site before publishing |

Poly Haven files were checked against the site's published checksums by `get_textures.py`.

Head, eyes, face controls, hair, clothes, print, stitches, buttons, dupatta, bangles, bindi and shoes: made from scratch in these scripts.
The curly-hair photo was used only as a guide for the hairstyle.
The style reference picture is for comparison only. Nothing from it is copied into the model.
