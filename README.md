# Modular Lithophane Cubes

Six 3D-printed lithophane light cubes that snap together in any formation. Only one cube is plugged in: magnets hold the cubes together, and copper tape bands around each cube carry power from cube to cube, so every cube lights up however you stack them.

<p align="center">
  <img src="photos/01_tower.jpg" width="23%">
  <img src="photos/02_pyramid.jpg" width="23%">
  <img src="photos/04_staircase.jpg" width="23%">
  <img src="photos/05_inverted_pyramid.jpg" width="23%">
</p>
<p align="center"><img src="photos/03_line.jpg" width="70%"></p>

More formations are in [`photos/`](photos/).

## How it works

Each cube is a printed box with a lithophane photo panel on the front and a short 5 V LED strip inside. Two loops carry power:

- **Front loop = +5 V**
- **Back loop = GND**

Inside each cube, a bare copper wire runs around the cube as a front ring and a back ring, and the LED strip is soldered between them. On the outside, two copper tape bands wrap around the four side faces (top, right, bottom, left), one over the front row of magnets and one over the back row. Each band is connected to the ring under it.

When two cubes touch, their front bands press together and their back bands press together, held tight by the magnets. Power flows through the copper bands, never through the magnets. One "power cube" has the USB cable, and every other cube gets power from whatever cube it touches.

```
   side view of one face (front of cube on the left)

   front band (+5V)                 back band (GND)
   ══════════════                   ══════════════      <- copper tape outside
     [mag]  [mag]                     [mag]  [mag]       <- magnets hold the cubes together
   ~~~~~~~~~~~~~~~~ front ring       ~~~~~~~~~~~~~~~~ back ring   <- bare wire inside
                 \______ LED strip on the back wall ______/
```

**Keep the two bands at least 5 mm apart everywhere.** If they touch, +5 V shorts straight to GND.

## Files

| Folder | Contents |
|---|---|
| `cad/stl/` | Print files: `cube_body.stl` (×5), `cube_body_power.stl` (×1, has a cable notch), `bezel.stl` (×6, the front frame that holds the lithophane) |
| `cad/step/` | The same parts as STEP files for editing in Fusion, Onshape, etc. |
| `cad/model.py` | [CadQuery](https://github.com/CadQuery/cadquery) script that generates every part. All dimensions are constants at the top |
| `cad/fitcoupons.py` | Generates small test plates to check magnet-pocket fit on your printer |
| `test-coupons/` | Ready-to-print fit coupons (pocket diameters 5.0–5.3 mm) |
| `lithophanes/` | `fix_border.py`, a script that cleans up lithophane STLs (see below) |
| `photos/` | Photos of different formations |

## Parts list

| Part | Notes |
|---|---|
| PLA filament | Any color for the cube bodies and bezels. White PLA for the lithophanes |
| Neodymium disc magnets, 3/16" × 1/16" (4.76 × 1.59 mm), N35–N52 | 24 per cube: 16 on the side faces, 4 on the front corners, 4 in the bezel. 144 total, so buy a 250-pack |
| 5 V USB COB LED strip with dimmer | 8.5 cm per cube. The power cube keeps the piece attached to the USB cable |
| 22 AWG solid tinned copper bus wire (bare) | About 5 m. Forms the inside rings |
| Copper foil tape with conductive adhesive, about 6 mm wide | For the outside bands |
| USB-A wall charger, 5 V, at least 2 A | Powers all 6 cubes |
| Super glue (gel type preferred), solder, soldering iron | |

## Printing

- **Cube bodies and bezels:** PLA, no supports, 5 mm brim.
- **Lithophanes:** white PLA, 0.1–0.12 mm layers, 100% infill, printed standing up. Each panel is 86 × 86 mm with a 3 mm solid border so it sits flat in the bezel.
- **Print the fit coupons first.** On my printer, 5.2 mm pockets fit the magnets on the side faces (printed sideways) and 5.0 mm fit the front corners. Adjust `MAG_D` and `MAG_D_CORNER` in `model.py` if yours differ.

## Lithophanes

I made the lithophanes with [ItsLitho](https://itslitho.com) at 86 × 86 mm. Then `lithophanes/fix_border.py` turns the outer 3 mm into a solid, full-thickness border so the panel seats cleanly in the bezel:

```bash
pip install trimesh numpy
python fix_border.py input.stl output.stl            # normal
python fix_border.py input.stl output.stl --mirror   # mirrored
```

The script expects ItsLitho's flat-panel STL layout (thickness along X); other generators may need tweaks.

**Tip:** the image is much sharper with the **bumpy side facing out**. If you want it that way, run the script with `--mirror` so the photo isn't backwards.

## Assembly

1. **Wire the rings.**
   - **Front ring:** thread bare bus wire through the 16 closed eyelets on the inside walls (4 per wall). The front magnet pockets are plain seats, so this wire never comes out of the cube.
   - **Back ring:** thread wire through the angled holes in the back row of magnet pockets, so it's exposed in each back pocket.
   - Start the two rings on opposite sides of the cube so their joints are far apart. Twist the ends together and solder each joint.
2. **Add the LED strip.** Cut an 8.5 cm piece (cut only at the copper pad pairs), stick it horizontally on the inside back wall, and solder **5V+ to the front ring** and **GND to the back ring**. For the power cube, use the piece still attached to the USB cable and route the cable out through the notch.
3. **Test before going further.** Touch jumper wires from the power cube's rings to each cube's rings. Every cube should light.
4. **Glue in the magnets** using the polarity map below. Keep glue on the pocket walls only.
5. **Add the copper bands.** Wrap one band around the four side faces over the front row of magnets and one over the back row, at least 5 mm apart. Connect each band to its ring (every cube gets both junctions):
   - **Front:** run a strip of copper tape from the front ring, over the front edge of the cube, to the front band. The bezel covers the front edge, so the strip is hidden.
   - **Back:** in one back pocket, push a short wire into the wire hole so it touches the exposed back ring, bring it out of the pocket, and tape the back band over it. The magnet still fits in that pocket on top.
6. **Press every band down hard**, especially over the junctions. Conductive adhesive only conducts where it's firmly pressed.
7. **Seat the lithophane** in the bezel and snap the bezel onto the front corners.

### Magnet polarity map

Mark one face of every magnet with a dot ("dot face"). Then orient them like this:

| Location | Dot faces |
|---|---|
| Top face | front row **out**, back row **in** |
| Bottom face | front row **in**, back row **out** |
| Right face | all **out** |
| Left face | all **in** |
| Cube front corners (where the bezel attaches) | **out** |
| Bezel corners | **in** |

With this map, any face of one cube attracts the matching face of another, in every orientation.

**Easier than dotting every magnet:** keep one dotted "reference" magnet. Snap each new magnet onto its dotted face; the new magnet's outward face is now its dot face.

### About the magnets

The magnets don't carry any current. Their job is to hold the cubes together and press the copper bands into firm contact, so stay with neodymium; ceramic magnets are too weak. I used N52, which is very strong. Running the copper bands over the magnets holds them in place and takes the edge off their pull. A cheaper, weaker grade like N35–N42 also works. Four magnets per face (two per band) means a cube can connect with just half a face touching, which allows offset formations like the staircase.

## Power

5 V COB strips like this draw roughly 0.1–0.2 A per 8.5 cm piece (estimate; check your strip's W/m rating), so all 6 cubes need about 1 A. A 2 A charger leaves plenty of headroom.

The junction where the power cube's ring connects to its outside band carries the current for every other cube, so build that one carefully: use a single layer of adhesive, lay 2–3 cm of flattened wire under the band, and press it down hard.

## Versions

- **Current files:** the front ring runs through eyelets inside the cube, so the front magnet pockets are plain seats. Easier to wire. **I haven't printed this version yet.**
- **[`v1-as-built`](../../tree/v1-as-built):** the exact files used for the cubes in the photos. Both rings run through the magnet pockets.

## Lessons learned

- **Magnets make unreliable electrical contacts here.** My first design passed current through the magnets onto the wire in each pocket. The wire sat slightly below the pocket floor, so contact came and went. Copper bands on the outside fixed it.
- **Super glue wicks.** Thin super glue creeps onto metal contacts and insulates them. Keep it away from anything electrical, and use gel glue.
- **Never solder near the magnets.** N52 magnets lose strength permanently above about 80 °C, and they snap onto the iron tip.
- **Copper tape adhesive is a weak spot.** "Conductive adhesive" conducts far worse than the copper itself, so give every adhesive junction a long, well-pressed contact.

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Print it, remix it and share it with credit, but don't sell it. See [LICENSE](LICENSE).
