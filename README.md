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

![How power flows between two cubes](docs/images/how-it-works.svg)

- Inside each cube, two bare wire rings carry power: the **front ring is +5 V** and the **back ring is GND**. A short LED strip on the back wall is soldered between them.
- Outside, two **copper tape bands** wrap around the four side faces, one over each row of magnets. Each band connects to the ring under it.
- When cubes touch, front band presses on front band and back band on back band. The **magnets** hold the cubes together and squeeze the bands into contact. No current goes through the magnets.
- The magnets follow a polarity pattern, so a cube turned backwards or upside down pushes away instead of shorting +5 V to GND.

## Guides

| Guide | For |
|---|---|
| **[Build guide](docs/build-guide.md)** | Making the cubes, step by step: parts, printing, lithophanes, wiring, magnets, copper bands |
| **[Test guide](docs/test-guide.md)** | Checks to run while building, with or without a multimeter |
| **[Setup guide](docs/setup-guide.md)** | Whoever receives the cubes: pictures in, connecting, troubleshooting |

## Versions

| Folder | Status | Difference |
|---|---|---|
| [`v1-as-built/`](v1-as-built/) | **Built and tested** (the cubes in the photos) | Both wire rings thread through the magnet pockets |
| [`v2/`](v2/) | **Not printed yet** | The front ring threads through 8 eyelets inside the cube instead, which is easier to wire |

The bezel (front frame) is the same in both.

## Other files

| Folder | Contents |
|---|---|
| `test-coupons/` | **Optional.** Small test plates to check magnet fit on your printer before printing cubes, plus the script that makes them. Not part of the build. |
| `lithophanes/` | `fix_border.py`: makes the 3 mm border of an ItsLitho lithophane solid so it sits flat in the bezel |
| `docs/images/` | Diagrams used in the guides |

## Parts at a glance

PLA (white for the lithophanes), 144 neodymium disc magnets 3/16" × 1/16", about 55 cm of 5 V USB COB LED strip, about 5 m of 22 AWG bare tinned bus wire, about 3 m of copper foil tape with conductive adhesive, gel super glue, solder, and a 5 V / 2 A USB charger. The full list with quantities is in the [build guide](docs/build-guide.md#2-parts-and-tools).

## Lessons learned

- **Magnets made unreliable electrical contacts.** My first design passed current through the magnets onto the wire in each pocket. The wire sat slightly below the pocket floor, so contact came and went. Copper bands on the outside fixed it.
- **Thin super glue wicks.** It creeps onto metal contacts and insulates them. Use gel glue and keep it away from anything electrical.
- **Never solder near the magnets.** N52 magnets lose strength permanently above about 80 °C, and they snap onto the iron tip.
- **Conductive adhesive is the weak spot.** It conducts far worse than the copper itself, so every adhesive junction needs a long, firmly pressed contact. This matters most on the power cube, whose junctions carry every other cube's current.
- **Lithophanes look sharper bumpy side out.** Generate them mirrored or not to match the side you'll display.

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Print it, remix it and share it with credit, but don't sell it. See [LICENSE](LICENSE).
