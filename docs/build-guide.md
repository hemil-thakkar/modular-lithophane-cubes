# Build guide

This guide takes you from a pile of filament to six lit cubes, one step at a time. It assumes you have never soldered or wired anything before. Read each step all the way through before you start it.

**Time:** about 3–5 evenings of hands-on work, plus print time. Each cube body is a long print (many hours), so start printing early.

**Other guides:**
- [Test guide](test-guide.md): the checks to run as you build, with a multimeter.
- [Setup guide](setup-guide.md): for whoever receives the cubes. How to put pictures in, connect cubes and fix problems.

---

## Contents

0. [How the cubes work](#0-how-the-cubes-work)
1. [Choose a version: v1 or v2](#1-choose-a-version-v1-or-v2)
2. [Parts and tools](#2-parts-and-tools)
3. [Safety](#3-safety)
4. [Print the parts](#4-print-the-parts)
5. [Make the lithophanes](#5-make-the-lithophanes)
6. [Mark your magnets](#6-mark-your-magnets)
7. [Wire the two rings](#7-wire-the-two-rings)
8. [Add the LED strip](#8-add-the-led-strip)
9. [First light test](#9-first-light-test)
10. [Glue in the magnets](#10-glue-in-the-magnets)
11. [Add the copper bands and junctions](#11-add-the-copper-bands-and-junctions)
12. [Bezel and lithophane](#12-bezel-and-lithophane)
13. [Final tests](#13-final-tests)
14. [Troubleshooting](#14-troubleshooting)
15. [Packing and shipping](#15-packing-and-shipping)

---

## 0. How the cubes work

![Exploded view of one cube](images/cube-parts.png)

Each cube has three printed parts:
- **The cube body:** a box with an open front.
- **The lithophane:** a thin white panel. It looks blank until light shines through it from behind, and then the photo appears.
- **The bezel:** a frame that holds the lithophane over the open front. It snaps on with 4 small corner magnets.

Each cube also has its own **LED strip** stuck to the inside back wall. One cube, the **power cube**, has the USB cable. Every other cube gets its power from whatever cube it touches.

![How power flows between two cubes](images/how-it-works.svg)

**The electrical idea in one paragraph.** Inside every cube there are two loops of bare wire: a **front ring** that carries +5 V, and a **back ring** that carries ground (GND, the "minus" side). The LED strip is soldered between the two rings, so it lights whenever power reaches them. On the **outside** of every cube are two loops of copper tape: a **front band** and a **back band**. Each band is connected to the ring underneath it by a **junction**. When two cubes touch, their front bands press together and their back bands press together, so power flows from band to band and into the next cube's rings. The magnets do two jobs: they hold the cubes together, and they squeeze the copper bands into firm contact. **No current goes through the magnets.**

**Why the magnets matter for safety.** The magnets are arranged in a pattern (the [polarity map](#polarity-map)) so that cubes only stick together the right way round. If a cube were turned backwards, its +5 V band would touch the neighbor's GND band, which is a short circuit. The magnet pattern makes a backwards or upside-down cube push away instead.

---

## 1. Choose a version: v1 or v2

The repo has two versions of the cube body. The bezel is identical in both.

| | [v1-as-built](../v1-as-built) | [v2](../v2) |
|---|---|---|
| Status | **Built and tested.** These are the exact files used for the cubes in the photos. | **Not printed yet.** Same design with easier wiring. |
| Front ring | Threads through the slanted holes in all 8 front magnet pockets | Threads through **8 eyelets** built into the inside walls (2 per wall). The front pockets are plain magnet seats. |
| Back ring | Threads through the 8 back magnet pockets | Same as v1 |
| Wiring effort | More threading, and the front ring is exposed in every front pocket | Less threading. The front ring stays inside the cube. |

![How the rings run in v1 and v2](images/ring-routing.png)

Everything else in this guide is the same for both versions. Where a step differs, it's marked **v1** or **v2**.

If you want the safest choice, use **v1**. If you're comfortable being the first to print v2, it should be easier to wire. Please report back how it goes.

---

## 2. Parts and tools

### Parts for 6 cubes

| Part | Total | Per cube | Notes |
|---|---|---|---|
| Cube body | 5 | 1 | `cube_body.stl` |
| Power cube body | 1 | (1 cube only) | `cube_body_power.stl`. Same as a regular body plus a cable notch in the back wall. |
| Bezel | 6 | 1 | `bezel.stl` (same file in v1 and v2) |
| Lithophane panels | 6 or more | 1 | 86 × 86 mm. Print a couple of spares to swap in. |
| Neodymium disc magnets, 3/16" × 1/16" (4.76 × 1.59 mm) | 144 | 24 | 16 on the side faces, 4 on the front corners of the body, 4 in the bezel. I used [Total Element N52, 250-pack](https://totalelement.com/products/3-16-x-1-16-inch-neodymium-rare-earth-disc-magnets-n48-150-pack) (pick N52 and 250 on that page), which leaves plenty of spares. A weaker grade like N35–N42 should also work and is cheaper, but I haven't tested it. Don't use ceramic (ferrite) magnets: they're too weak to press the bands together. |
| 5 V USB COB LED strip with an inline dimmer/switch | about 55 cm | 8.5 cm | I used [this BTF-LIGHTING FCOB strip](https://www.amazon.com/dp/B0GSZG1P6S) in warm white. "COB" strips give an even glow with no visible dots. If you buy a different one, it must be the **5 V USB** type: 12 V and 24 V strips won't light from USB. |
| Bare solid tinned copper bus wire, 22 AWG | about 5 m | about 75 cm | I used [this 22 AWG bus wire](https://www.amazon.com/dp/B00B8866BA). It must be bare (no insulation), solid (one strand) and tinned (silver colored). |
| Copper foil tape with conductive adhesive, about 6 mm wide | about 3 m | about 45 cm | For the outside bands and the front junction. [Adafruit's 6 mm tape](https://www.adafruit.com/product/1128) is the right width. Wider tape works too; cut it down with scissors. |
| Super glue, **gel** type | 1 tube | | Gel stays where you put it. Thin super glue creeps onto contacts and insulates them. |
| Solder (rosin core) | a little | 4 joints | 63/37 leaded is easiest to use, if your space allows it. Lead-free also works. |
| Electrical tape | a little | | To cover solder joints. |
| USB-A wall charger, 5 V, at least 2 A | 1 | | Powers all 6 cubes. |

### Tools

| Tool | What it's for |
|---|---|
| 3D printer | Everything printed |
| Soldering iron with a fine tip | 4 joints per cube (2 strip joints, 2 ring joints) |
| Flush cutters or small pliers | Cutting and bending wire |
| Tweezers | Placing magnets and wire |
| Toothpicks | Applying glue |
| Fine-tip permanent marker | Marking magnets |
| Scissors and a ruler | Cutting tape and LED strip |
| Straightened paperclip or 1–1.5 mm drill bit | Clearing wire holes |
| Multimeter (optional but very useful) | The checks in the [test guide](test-guide.md) |

---

## 3. Safety

- **Strong magnets pinch.** Two N52 magnets snapping together can pinch skin and can shatter if they collide hard. Slide them apart instead of pulling.
- **Keep loose magnets away from children and pets.** Swallowed magnets can stick together through the intestines and are a medical emergency.
- **Never heat a magnet.** N52 magnets permanently lose strength above about 80 °C (176 °F). Never solder onto a magnet, and keep magnets off the bench while the iron is hot. Magnets also jump onto the iron's tip, which is plated with iron.
- **PLA softens at about 60 °C.** Touching the iron to a printed part leaves a dent. That's cosmetic, but don't let a pocket wall melt.
- **Soldering:** work with airflow or a fume extractor, and wash your hands afterwards, especially with leaded solder. The iron is over 300 °C. Always put it back in its stand.
- **Never let the front and back circuits touch.** That's a short circuit across the charger. The charger will protect itself, but find and fix the short before plugging in again.

---

## 4. Print the parts

### Print settings

| Part | Qty | Orientation on the plate | Settings |
|---|---|---|---|
| `cube_body.stl` | 5 | **Back face down**, open front facing up | 0.2 mm layers, 3 walls, 15% infill, **no supports**, 5 mm brim |
| `cube_body_power.stl` | 1 | Back face down, open front up | Same as above |
| `bezel.stl` | 6 | Front face down (smooth side on the plate) | 0.2 mm layers, 3 walls, 15% infill, no supports |
| Lithophane panels | 6+ | **Standing upright** on the 86 mm edge | **White** PLA, 0.1–0.12 mm layers, **100% infill**, slow outer walls, brim to keep them standing |
| Fit coupons (`test-coupons/`), **optional** | 1 plate | As laid out in the file (the coupons stand on edge, so the pockets print sideways like the cube's side faces) | Default settings |

Notes:
- **The fit coupons are optional.** They're only a quick test of magnet fit, not part of the cubes. Printers make small holes slightly undersized by different amounts, so if you want to be sure the magnets will fit your printer's pockets before spending hours on cube bodies, print them first (test 1 in the [test guide](test-guide.md)). Otherwise skip them.
- **The brim matters on the bodies.** Large flat bottoms tend to lift at the corners (warp). A 5 mm brim holds them down.
- **Never turn supports on for the bodies.** Supports inside the small pockets and wire holes are almost impossible to dig out. Some slicers add supports for the 4 small bezel-support blocks in the front corners. Those are fine to leave out; the blocks print acceptably without them.
- **v2 eyelets** are angled underneath so they print without supports in this orientation. If you print the body in a different orientation, check them in the slicer preview.
- **Color:** any color works for the bodies and bezels. Thin pink or light PLA glows slightly when lit, which looks nice. If you want no glow, use a darker color. The **lithophanes must be white.**

### Clean up each body

1. **Clear the wire holes.** Push a straightened paperclip or a 1–1.5 mm drill bit through every slanted wire hole. They print small and sometimes close up partly.
   - v1: every one of the 16 pockets has 2 holes, so 32 holes per cube.
   - v2: only the 8 back pockets have holes, so 16 per cube. Also check that you can see light through each of the 8 eyelets.
2. **Test-fit a magnet** in one pocket on each face. It should press in with your thumb. Pop it out with a fingernail. If it won't go in, twist a 5 mm drill bit in the pocket by hand.
3. **Sand off any blobs or strings** on the four side faces. Those faces must be flat so cubes sit flush.
4. **Test-fit a bezel** on the front. It should sit flush with the cube's sides.

---

## 5. Make the lithophanes

A lithophane is a photo turned into a 3D surface: thick where the photo is dark, thin where it's light. Light shining through shows the picture.

1. **Pick and crop your photos square.** Faces should be fairly large in the frame. Busy backgrounds look noisy at this size.
2. **Generate the lithophane** in [ItsLitho](https://itslitho.com) (free account) with these settings:
   - Shape: **flat panel**
   - Size: **86 × 86 mm**
   - Border: **3 mm**
   - Minimum thickness **0.8 mm**, maximum **2.76 mm**
   - Mirror image: see step 4 below
   - Download as **STL**
3. **Fix the border** with the script in this repo, so the outer 3 mm is solid and sits flat in the bezel:
   ```bash
   pip install trimesh numpy
   python lithophanes/fix_border.py photo.stl photo_fixed.stl
   ```
4. **Decide which side faces out, and set mirroring to match.** The picture is **much sharper with the bumpy side facing out** (toward the viewer).
   - I generated mine with ItsLitho's **mirror image ON**. Those read correctly from the **smooth** side, and look backwards from the bumpy side.
   - So for **bumpy side out**, generate with mirror image **OFF**. If you already have mirrored files, run the script with `--mirror` at the end to flip them back.
   - Before printing all of them, print one and check it in front of a phone flashlight: text or a recognizable background should read the right way round from the side you want facing out.
5. **Print in white PLA**, standing upright (see the print settings above).

---

## 6. Mark your magnets

Every magnet has two faces with opposite poles. The cube design only works if every magnet faces the right way, so you need a way to tell the faces apart.

**The reference-magnet method (fastest):**
1. **Make a reference magnet.** Take one magnet and put a clear marker dot on one face. That's your **dot face**. Make a second reference the same way, and check that the two dotted faces **push each other away**. If they attract, you dotted opposite poles: wipe one and redo it.
2. **For every new magnet,** snap it onto a reference magnet's **dotted** face. The new magnet's face that is now **pointing away** from the reference is a "dot face" (same pole as the dot). The face touching the reference is the plain face.
3. **Hold it by its edges** as you pull it off, so you don't lose track of which face was outward. Glue it in right away, dot face out or in as the map says (step 10). You can also put a quick dot on it with the marker while it's still on the reference.

Which pole is actually north doesn't matter. Only consistency matters.

**Keep marker ink off any face that will touch a contact.** It hasn't caused trouble in my build, but ink is an insulator.

---

## 7. Wire the two rings

Each cube gets two closed loops of bare bus wire: the **front ring** (+5 V) about 12 mm behind the front edge, and the **back ring** (GND) about 12 mm in front of the back wall.

![Ring routing, v1 vs v2](images/ring-routing.png)

**Before you start**
- **Straighten the wire.** Hold one end with pliers and pull the other end firmly. Straight wire threads far more easily.
- **Work through the open front.** Reach in to push and pull the wire from inside.
- **The two rings must never touch each other.** Anywhere they come close, keep a clear gap.

### Back ring (v1 and v2), about 60 cm of wire

The back ring threads through the 8 back magnet pockets (2 per side face). Each pocket has **two slanted holes 3 mm apart** joined by a small groove in the pocket floor.

1. **Start at one back pocket.** From inside the cube, push the wire **out** through the pocket's first hole, lay it across the groove, and push it **back in** through the second hole. Pull it through until about 15 cm hangs inside. That's the tail.
2. **Go around the cube in order:** the 2 back pockets on the top face, then the right face, the bottom face and the left face. At every pocket: out one hole, across the groove, back in the other.
3. **Close the loop.** After the 8th pocket, bring the wire back to the starting tail and **twist the two ends together** 4–5 turns. Leave about 10 cm of twisted tail. It will reach the LED strip.
4. **Snug it up.** Gently pull the slack out of each stretch so the wire lies flat against the inside walls. Don't pull so hard that a bridge lifts out of its groove.

### Front ring, about 70 cm of wire

**v1:** exactly like the back ring, through the 8 **front** magnet pockets.

**v2:** through the **8 eyelets** on the inside walls instead (2 per wall, near the front). The eyelets are closed loops, so you thread the wire through them like a needle:
1. Start at one eyelet and leave about 20 cm of tail.
2. Thread through each eyelet in order, going around all four walls.
3. At each inside corner, bend the wire around the corner and keep going.
4. Back at the start, twist the two ends together, leaving a tail of about 15 cm.
5. Pull out the slack so the wire runs straight and close to the walls between eyelets.

**Start the two rings on opposite sides of the cube** so their twisted joints end up far apart. That makes an accidental touch less likely.

### Solder the ring joints

A twisted joint can loosen over time, so solder each ring's twist (do this with no magnets anywhere nearby):
1. Heat the twist with the iron for about 2 seconds.
2. Touch solder to the twist (not the iron). It should flow into the twist and look shiny.
3. Let it cool without moving it.

---

## 8. Add the LED strip

![LED strip wiring on the back wall](images/led-wiring.svg)

### Cut the strip

1. **Find the cut points.** The strip can only be cut across its pairs of copper pads, usually marked with a line or a scissors icon. COB strips have cut points very close together.
2. **Power cube first:** measure **8.5 cm from the USB cable end** (from the clear cap) and cut at the nearest cut point. **Keep the cable attached.**
3. **Cut 5 more pieces of 8.5 cm** for the other cubes. The inside back wall is only 92 mm wide, so 8.5 cm fits with room for the joints.
4. **Read the pad labels** at each cut end: **5V / +** and **GND / −**. Mark the + side with a marker if the print is tiny.

### Mount it

1. **Power cube only, route the cable first.** Lay the cable into the notch at the bottom of the back wall so the plug end hangs outside. **Tie a loose overhand knot** in the cable just inside the wall. If someone yanks the cable, the knot catches on the wall instead of ripping the solder joints.
2. **Peel the backing and press the strip across the middle of the back wall,** horizontally, with the LEDs facing the front. Put the free end (no cable) on the side nearest the ring tails.

### Solder the two joints

The rule never changes: **strip + goes to the FRONT ring. Strip − (GND) goes to the BACK ring.**

1. **Set the iron to 330–350 °C** and wipe the tip on the sponge or brass wool.
2. **Tin the pads.** Touch the iron to the + pad and feed in a little solder so it leaves a small shiny bump. Do the same on the − pad.
3. **Trim and tin the tails.** Cut the front ring's tail so it just reaches the + pad with about 1 cm to spare, and coat its last 3 mm with solder. Do the same with the back ring's tail for the − pad.
4. **Join them.** Hold the front-ring tail on the + pad and touch the iron for about 2 seconds, until both solder bumps melt together. Lift the iron and hold the wire still for 5 seconds. Then the back-ring tail on the − pad.
5. **Insulate.** Cover each joint with a small piece of electrical tape so the + and − wires can't touch.
6. **Keep the tails apart.** Where the front-ring tail crosses the back ring on its way to the strip, wrap the tail in electrical tape.

**Soldering tips**
- **Heat the wire, then feed solder to the wire,** on the side opposite the iron. Solder flows toward heat. If you melt solder onto the iron and carry it over, its flux burns off and it balls up instead of sticking.
- **A small bead of solder on the iron's tip** helps heat flow into round wire much faster than a dry tip.
- **Good joint:** shiny and smooth, wire outline visible. **Bad joint:** dull, grainy, or a ball sitting on top. Reheat it.

---

## 9. First light test

Do this on the **power cube and one regular cube** before building the other four.

1. Plug in the power cube and press the cable's button. **Its strip should light.** If not, check the button, then the two strip joints.
2. Take two short pieces of wire. Hold one between the power cube's **front ring** and the regular cube's **front ring**, and the other between the two **back rings**. **The regular cube should light.**
3. If it doesn't light, swap the two wires **for a moment only**. If it lights now, that cube's strip is soldered backwards: swap its two strip joints.

The [test guide](test-guide.md) has multimeter checks for each ring, too.

---

## 10. Glue in the magnets

### Polarity map

![Magnet polarity map](images/polarity-map.svg)

| Location | Front row (next to the front) | Back row |
|---|---|---|
| Top face | dot **OUT** | dot **IN** |
| Bottom face | dot **IN** | dot **OUT** |
| Right face | dot **OUT** | dot **OUT** |
| Left face | dot **IN** | dot **IN** |
| Body front corners (4) | dot **OUT** | |
| Bezel corners (4) | dot **IN** | |

"Right" and "left" are as seen **from the front** of the cube.

### Glue them in

1. **Do one face at a time,** and check each magnet against the map before glue touches it.
2. **Put a tiny dab of gel super glue on the pocket's side wall** with a toothpick. Never on the pocket floor or the wire: glue doesn't conduct, and in v1 the ring wire is in the pocket.
3. **Press the magnet straight down** and hold it for 30 seconds. It should sit level, not tilted.
4. **Keep loose magnets and steel tools away** while the glue sets. A magnet flying across the bench yanks a fresh one out.
5. **Check the face before the glue sets fully.** Hold a reference magnet with its dot facing the cube. It should **push away from every dot-OUT magnet** and **pull toward every dot-IN magnet.** If one does the opposite, pop it out right away and flip it.

**Glue tips**
- **Gel, not thin super glue.** Thin super glue wicks into every gap and creeps onto surfaces.
- **If glue gets on top of a magnet,** scrape it off with a hobby knife held almost flat once it's dry. The copper band will lie on that surface.
- **The copper bands also hold the magnets in** (step 11), so a perfect glue job isn't critical.

---

## 11. Add the copper bands and junctions

![Copper band layout on one face](images/band-layout.svg)

### The bands

Each cube gets two bands of copper tape, each one a closed loop around the four side faces (top, right, bottom, left).

1. **Cut a strip about 45 cm long** for the front band. Leave the backing on for now.
2. **Start in the middle of one face,** centered over the front row of magnet pockets (12 mm from the front edge).
3. **Peel a few centimeters of backing at a time** and press the tape down as you go. Run it straight across each face and **fold it firmly around each corner.**
4. **Overlap the ends by about 1 cm** when you come back around. Copper on copper there is fine.
5. **Do the same for the back band,** centered over the back row of pockets (12 mm from the back edge).
6. **Rub every centimeter down hard** with a fingernail or the back of a spoon, especially over the magnets and around the corners. Conductive adhesive only conducts where it's pressed firmly.

**The two bands must never touch,** anywhere. With this layout they're about 65 mm apart, but watch for tape ends or wrinkles that wander.

**Why the bands go over the magnets:** they help hold the magnets in place, and they slightly reduce the pull between cubes, which makes N52 magnets easier to separate.

### The junctions (every cube gets both)

![Junction details](images/junctions.svg)

**Front junction: front ring to front band.**
1. Cut a strip of copper tape about 3 cm long.
2. Stick one end onto the **front ring wire** inside the cube, pressing it hard around the wire. Pick a spot in the middle of a wall, away from the corner magnets.
3. Run the strip along the inside of the wall to the **front edge of the cube**, fold it over the edge, and bring it down the outside of the face until it lies on top of the **front band.**
4. Press it down hard over the whole length. The bezel covers the front edge, so the strip is hidden.

**Back junction: back ring to back band.**
1. Take a short piece of bare bus wire, about 3–4 cm.
2. In one **back-row magnet pocket**, push one end of it into a wire hole beside the back ring wire so the two wires touch. If the magnet is already glued there, use a pocket on another face, or do this before gluing.
3. Bend the wire up out of the pocket and lay it flat along the outside of the face, in the path of the back band.
4. The magnet goes into the pocket on top, and the back band is taped over the magnet and over the flat wire. Press hard over the wire.
5. **Better, if you have an iron handy:** solder the short wire to the back ring's bridge in the pocket **before** the magnet goes in, then let it cool fully.

### Extra care on the power cube

The power cube's two junctions carry the current for **every other cube**, up to about 0.5–0.85 A with all 6 lit. Make them as strong as you can:
- Use **a single layer of adhesive** between wire and band. Don't stack a connector strip on top of the band.
- Lay **2–3 cm of flattened wire** under the band, not just a short end. Squeeze the wire flat with pliers first.
- Optionally use **2 junctions per band** on the power cube, on different faces.

---

## 12. Bezel and lithophane

1. **Glue 4 magnets into the bezel's corner pockets, dot IN.** Glue 4 into the body's front corner pockets, **dot OUT** (if you didn't already in step 10). With every body corner dot-out and every bezel corner dot-in, the bezel snaps on in any rotation.
2. **Put the lithophane in the bezel.** Lay the bezel face down on a soft cloth. The shallow square pocket on its back faces up. Drop the lithophane in, with the side you chose to face out (step 5) facing **down**, toward the bezel's window.
3. **Snap the bezel onto the cube.** Keep a finger on the lithophane and bring the bezel to the cube's front. The magnets pull it into place. The small blocks in the cube's inside corners stop the panel falling in.

---

## 13. Final tests

Run the two-cube and six-cube tests in the [test guide](test-guide.md). In short:
- Every cube lights through **each of its four faces** against the power cube.
- All 6 cubes in a line with the **power cube at one end** (the hardest case) stay evenly bright for 10 minutes, and nothing gets more than slightly warm.
- A cube turned backwards or upside down **pushes away**.

---

## 14. Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| Power cube doesn't light on its own | Cable button off, bad strip joint, or strip soldered backwards | Press the button. Re-melt both strip joints. If still dark, swap them. |
| A cube is dark in every position | Bad strip joint, strip backwards, or a junction not conducting | Test it with jumper wires straight to its rings (step 9). If it lights, the junctions or bands are the problem. If not, the strip joints. |
| A cube is dark on one face only | That face's band is lifted or dirty, or the neighbor's is | Rub the bands down hard on both cubes. Wipe them with rubbing alcohol. |
| Flickers when nudged | Light contact pressure or a lifted band | Press the bands down. Check the magnets on that face aren't sunk too deep. |
| Far cubes dimmer than near ones | Weak junction on the power cube | Rebuild the power cube's junctions with longer, flattened wire (step 11). |
| Charger shuts off | Short circuit: front and back circuits touching somewhere | Unplug. Check for touching ring tails, a wandering band edge, or a cube turned the wrong way. |
| Two cubes push apart | One cube is turned the wrong way, or a magnet is flipped | Check orientation. If it's correct, test each magnet with a reference magnet and flip the wrong one. |
| Bezel won't snap on in some rotations | A corner magnet is flipped | Test with a reference magnet: body corners dot OUT, bezel corners dot IN. |
| Photo looks backwards | Lithophane faces the wrong way in the bezel | Flip it over (see step 5 about mirroring). |
| Super glue on a contact | Thin glue wicked across | Scrape with a hobby knife, then wipe with acetone on a cotton swab (keep acetone off the PLA). |

---

## 15. Packing and shipping

1. **Wrap each lithophane separately** between two pieces of cardboard. They're the only truly fragile parts.
2. **Ship the bezels attached to the cubes,** without the lithophanes inside, so nothing rattles around in the open cube.
3. **Put cardboard between cubes.** Otherwise the magnets snap them together hard enough to chip edges, and pulling them apart scuffs the copper bands.
4. **Wrap each cube** in bubble wrap or cloth. Coil the power cable and tape it to the back of the power cube.
5. **Add the charger** and a printed copy (or a link) of the [setup guide](setup-guide.md).
6. **Keep the box out of heat.** PLA can warp above about 55 °C (130 °F), for example in a hot car.

Small magnets sealed inside a product normally ship as an ordinary parcel. Check with your carrier if you're unsure.
