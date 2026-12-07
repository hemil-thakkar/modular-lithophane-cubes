# v2: easier wiring

**Status: not printed yet.** If you build it, please open an issue and say how it went.

| File | Print | Notes |
|---|---|---|
| `cad/stl/cube_body.stl` | 5 | Regular cube body |
| `cad/stl/cube_body_power.stl` | 1 | Same, plus a cable notch at the bottom of the back wall |
| `cad/stl/bezel.stl` | 6 | Front frame (identical to v1's) |
| `cad/step/*.step` | | Same parts for editing in other CAD programs |
| `cad/model.py` | | CadQuery script that generates all of them |

**What changed from v1:**
- **8 closed eyelets** are built into the inside walls (2 per wall, about 12 mm behind the front edge). The front wire ring threads through them, so it never leaves the cube.
- The **front-row magnet pockets are plain seats:** no groove, no wire holes.
- The **back row is unchanged:** the back ring still threads through the back pockets, which the back junction needs.
- The eyelets are angled underneath so they print without supports when the body prints back-face-down.

**Changing the design:** all key dimensions are named at the top of `cad/model.py` (for example `MAG_D` for the pocket diameter, `EYE_U` for the eyelet positions). Edit one, run `python model.py` with [CadQuery](https://github.com/CadQuery/cadquery) installed, and it writes new STL files.
