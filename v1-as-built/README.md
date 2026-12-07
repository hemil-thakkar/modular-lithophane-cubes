# v1: as built

**Status: built and tested.** These are the exact files used to print the six cubes in the [photos](../photos).

| File | Print | Notes |
|---|---|---|
| `cad/stl/cube_body.stl` | 5 | Regular cube body |
| `cad/stl/cube_body_power.stl` | 1 | Same, plus a cable notch at the bottom of the back wall |
| `cad/stl/bezel.stl` | 6 | Front frame (identical to v2's) |
| `cad/step/*.step` | | Same parts for editing in other CAD programs |
| `cad/model.py` | | CadQuery script that generates all of them |

**How v1 differs from v2:** both wire rings thread through the slanted holes in the magnet pockets, so the front ring is exposed in all 8 front pockets. v2 runs the front ring through eyelets inside the cube instead. Everything else is the same, and the [build guide](../docs/build-guide.md) covers both.
