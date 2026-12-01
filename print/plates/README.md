# Print-ready plates: 4-tool SV08 Max INDX set

`SV08-MAX-INDX-4-tool-Bambu-H3C-PC.3mf` is a **Bambu Studio project** with every part needed for a
**4-tool** INDX conversion on an SV08 Max with the **Sovol enclosure**, laid out on 5 plates.
It was built on 17 Nov 2026 for a Bambu Lab H3C, Bambu PC filament and a 0.4 mm nozzle.

| Plate | Contents | Time / PC (Bambu estimate) |
|---|---|---|
| 1 | Shrinkage test (XY frame + Z tower) + spool-side x4 PTFE comb fit test, **print first** | 1.7 h, 24 g |
| 2 | Toolhead mount MGN12 v2.0 + dock spacers **T0–T3** + Demon face (0.16 mm layers) | 1.4 h, 18 g |
| 3 | 4 rail mounts, 6 bed spacers v2.0, belt helper | 5.6 h, 132 g |
| 4 | INDX LINK base/cover/mount + enclosure mount, PTFE holders, rear fan spacer, tool-side x4 comb | 7.1 h, 171 g |
| 5 | Rear left/right mountings (Sovol enclosure) | 5.3 h, 135 g |
| | **Total** | **≈ 21 h, ≈ 480 g PC** |

Previews: [plate 1](preview/plate_1.png) · [2](preview/plate_2.png) · [3](preview/plate_3.png) ·
[4](preview/plate_4.png) · [5](preview/plate_5.png)

## ⚠ Shrinkage is built into this file

Every part in this project is **scaled to 100.36 % in X/Y** (Z stays at 100 %), which compensates
the 99.64 % shrinkage measured on the H3C with Bambu PC. Filament Shrinkage in the preset stays at
100 %. Don't set both, or the correction is applied twice.

**If you use a different printer or filament:**
1. Print plate 1 only (or `shrinkage-test-XY-frame-and-Z-tower.stl`) and let it cool on the plate.
2. Measure the frame near the top of its walls: outside width *a*, outside depth *b*, inside width *c*, inside depth *d*,
   and the tower height *e*.
3. XY % = (a + b + c + d) / 380 × 100. Z % = e / 50 × 100.
   Adding the inside and outside sizes cancels out line-width error.
4. Reset every part's scale to 100 % and apply your own XY correction (as scale or as Filament Shrinkage, not both).

Measured on the H3C: 99.66 % and 99.61 % on two prints (average 99.64 %). Z was 99.96 %, so no Z correction was needed. A check
print at 100.36 % came out 100.02 % XY.

## Settings saved on each part

The walls, infill, wall order and sacrificial layer are set on each part, not just in the preset, so a preset
reset can't strip them:

- 4 walls, 40 % gyroid, supports off, Arachne, wall order inner/outer/inner.
- **Sacrificial bridge layer** over counterbored holes. Clear it with a drill bit or hex key before fitting screws,
  mainly on the plate 3 rail mounts.
- 5 mm brim on long and flat parts only. Precision parts have none.
- Bed: textured PEI with a thin layer of glue stick. Keep the PC dry.

Before sending a plate, compare the sliced time with the table above. A much shorter time means the
settings were lost.

## Not in this project

Z height shims, open-frame rear mountings, x5/x6/x8 combs and dock spacers T4+. These are all in `print/` if you
need them.
