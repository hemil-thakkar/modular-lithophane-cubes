# Test guide

These checks catch problems early, while they're still easy to fix. Each test says **when** to do it in the [build guide](build-guide.md), **what you need**, the exact steps, and what each result means.

Tests 2–4 are much easier with a **multimeter**, but each one also has a no-meter version.

| Test | When | What it proves |
|---|---|---|
| [1. Magnet fit](#test-1-magnet-fit-coupons) (optional) | Before printing the cube bodies | Magnets fit your printer's pockets |
| [2. Rings and strip](#test-2-rings-and-strip-one-cube-before-magnets) | After build step 8, before magnets | Each cube's wiring is right |
| [3. Bands and junctions](#test-3-bands-and-junctions-one-cube) | After build step 11 | Power gets from the rings to the outside bands |
| [4. Two cubes](#test-4-two-cubes-every-face) | After the first two cubes are finished | Cube-to-cube connection works on every face |
| [5. All six](#test-5-all-six-cubes) | After all six are finished | The full set works under the heaviest load |

---

## Using a multimeter

You only need two modes.

**Continuity mode** (symbol looks like a sound wave or a speaker, often shared with the diode symbol ▶|). The meter **beeps** when the two probes are connected through something that conducts. Fast for yes/no checks.

**Resistance mode (Ω)** gives a number in ohms. Lower means a better connection.

**Setup:**
1. Plug the **black lead into COM** and the **red lead into the jack marked V Ω** (not the one marked A, mA or 10A).
2. **Unplug the cubes.** Continuity and resistance must be measured with the power **off**. Measuring a powered circuit gives wrong readings and can damage the meter.
3. Touch the probe tips together. Continuity mode should beep. Resistance mode should read about 0.1–0.3 Ω, which is just the leads.
4. **Many bench meters have a Null or REL button.** Press it while the probes touch, and from then on the meter subtracts the leads for you.

**Reading the screen:**
- **OL, OVLD, or a "1" on the far left:** open circuit. Nothing connects the probes.
- **A small steady number (under about 1 Ω):** good connection.
- **A number that jumps around:** a weak or partial contact.

**Tips:**
- Probe tips are sharp and can poke through a thin film of glue or ink that a gentle contact wouldn't. When testing a contact surface, also press the real mating part against it (another cube's band, for example) and measure through that.
- Most probe tips are steel, so magnets jump onto them. Hold the part steady.

---

## Test 1: Magnet fit (coupons)

**Optional.** The coupons are only for testing magnet fit. They aren't part of the build, and you can skip this test and print the cube bodies directly.

**When:** before printing any cube bodies.
**You need:** the fit-coupon plate from `test-coupons/` (pocket diameters 5.0, 5.1, 5.2 and 5.3 mm, each with a shallow "P" column and a deeper "R" column), 2–4 magnets.

**Why:** printers make small holes slightly smaller than designed, by different amounts. This finds the pocket size that holds a magnet on **your** printer.

1. Print the coupon plate. It takes a few minutes.
2. Press a magnet into a pocket of each size with your thumb.
3. **Pick the smallest size where the magnet presses in fully,** snug, without forcing. On my printer: 5.0 and 5.1 were too tight, while **5.2** and 5.3 both fit. I used 5.2.
4. Check depth with two magnets: put one in a **P** pocket on one coupon and one in an **R** pocket on another, and press the coupons face to face. They should close with no gap and no rocking.

**Result:**
- **5.2 fits:** print the cube bodies as they are.
- **Another size fits better:** change `MAG_D` at the top of `v2/cad/model.py` (or `v1-as-built/cad/model.py`) to your size, run the script to regenerate the STL files, then print. Note: the side-face pockets print sideways and come out tighter than the front-corner pockets, which print facing up (`MAG_D_CORNER`, 5.0 mm on my printer).

---

## Test 2: Rings and strip (one cube, before magnets)

**When:** after build step 8 (rings wired, strip soldered), before gluing any magnets.
**You need:** a multimeter (or the power cube plus two short jumper wires).

### With a multimeter (cube unplugged)

| Probe 1 | Probe 2 | Should read | If not |
|---|---|---|---|
| Front ring, one side | Front ring, the opposite side | Beep / under 1 Ω | The ring is broken somewhere, or its twist isn't soldered |
| Back ring, one side | Back ring, the opposite side | Beep / under 1 Ω | Same, for the back ring |
| Front ring | Strip **+** pad | Beep / under 1 Ω | The + joint is bad, or soldered to the wrong ring |
| Back ring | Strip **−** pad | Beep / under 1 Ω | The − joint is bad, or soldered to the wrong ring |
| **Front ring** | **Back ring** | **No beep / OL or a high number** | **Short circuit.** The rings or their tails touch somewhere. Find it before ever plugging in. |

The last row may show a reading rather than OL in diode mode because of the LEDs. In resistance mode it should be well above 1 Ω. A beep at near 0 Ω means a real short.

### Without a meter

1. Plug in the power cube. Its own strip should light.
2. Run a jumper wire from the power cube's front ring to this cube's front ring, and another between the back rings.
3. **This cube lights:** pass.
4. **Doesn't light:** swap the jumpers for a moment only. If it lights now, this cube's strip is soldered backwards. Swap its two joints.

---

## Test 3: Bands and junctions (one cube)

**When:** after build step 11 (magnets glued, bands and junctions on).
**You need:** a multimeter, or the power cube.

### With a multimeter (unplugged)

| Probe 1 | Probe 2 | Should read |
|---|---|---|
| Front ring (inside) | Front band, on **each** of the 4 faces in turn | Under 1 Ω on every face |
| Back ring (inside) | Back band, on each of the 4 faces | Under 1 Ω on every face |
| Front band | Back band | **OL / no beep** (no short) |

A reading under 1 Ω on one face but not another means the band has a break or a lifted section between them. Usually a corner wasn't pressed down, or the overlap didn't stick.

**Power cube:** also check that the readings stay steady while you press and flex the junction areas. Its junctions carry the most current.

### Without a meter

Do test 4 directly. It tests the same things.

---

## Test 4: Two cubes, every face

**When:** after the power cube and one regular cube are fully finished.
**You need:** the two cubes and the charger.

Plug in the power cube and turn it on. Call the other cube **X**.

- [ ] X's **left** face against the power cube's **right** face: X lights
- [ ] X's **right** face against the power cube's **left** face: X lights
- [ ] X sitting **on top of** the power cube: X lights
- [ ] The power cube sitting **on top of** X: X lights
- [ ] X **half on, half off** the power cube (offset by half a face, like a staircase step): X lights
- [ ] X turned **backwards** (picture facing away): it **pushes away** and won't connect
- [ ] X turned **upside down**: it **pushes away** and won't connect
- [ ] In every connected position, X is **not noticeably dimmer** than the power cube
- [ ] Wiggle X gently in each position: **no flicker**

**If a check fails:**

| Problem | Likely cause | Fix |
|---|---|---|
| X dark in one position only | The touching bands aren't in firm contact on that face pair | Rub the bands down on both faces. Wipe both with rubbing alcohol. |
| X dark in every position | X's junctions, or X's strip | Run test 3 on X |
| Flickers when wiggled | Light contact | Press the bands down harder. Check no tape edge or glue blob holds the faces apart. |
| A backwards cube sticks | A magnet is flipped | Test each magnet on that face with a reference magnet and flip the wrong one |

Then build the other four cubes, and run this test on each one against the power cube.

---

## Test 5: All six cubes

**When:** all six are finished.

- [ ] **Line of six with the power cube at one end.** This is the hardest case: the junctions next to the power cube carry every other cube's current. The far end should be as bright as the near end, or very close.
- [ ] **Leave that line on for 10 minutes.** Then touch each cube, and especially the power cube's junction areas. They should be at most slightly warm.
- [ ] Build a **pyramid**, a **staircase** and a **2 × 3 block**. All six light in each.
- [ ] **Wiggle each cube gently** in a stack. No flicker.
- [ ] **Every bezel snaps on in all 4 rotations.**
- [ ] **Every lithophane** reads the right way round from the front with the lights on.

**If the far cubes are dimmer,** the power cube's junctions are the weak point. Rebuild them with a longer, flattened wire under the band (build guide, step 11). Putting the power cube in the **middle** of a line also halves the current through each of its junctions.

---

## Results log

Copy this into your notes and fill it in as you go.

| Test | Result | Notes |
|---|---|---|
| 1. Pocket size that fits | | |
| 1. P + R depth pair sits flat? | | |
| 2. Ring and strip checks, per cube | | |
| 2. Front-to-back short check, per cube | | |
| 3. Ring-to-band on all 4 faces, per cube | | |
| 4. Two-cube checks, per cube | | |
| 5. Line with power at the end: even brightness? | | |
| 5. Warmth after 10 minutes | | |

My results with the v1 build, for comparison: pockets **5.2 mm** (side faces) and **5.0 mm** (front corners), depths **1.4 mm** (top and right faces) and **1.8 mm** (bottom and left faces). All six lit evenly in a line with the power cube at the end.
