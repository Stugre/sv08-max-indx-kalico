# SV08 Max INDX print set

Source: 3DPrintDemon's *Official INDX Sovol SV08 OG & SV08 Max Integrations* on Printables (page updated 23 Aug 2026),
GPL-3.0. Only the **SV08 Max** parts are here. The folders are numbered in the order you'll fit the parts.

**Before printing:** calibrate your slicer's **Shrinkage XY and Z** for the filament you'll use. The designer says this
is required, because the tolerances are very tight.
**All parts:** slicer supports off, 3–4 walls, 40 %+ gyroid infill.

**This build has 4 tools.** You need dock spacers **T0–T3** + the Demon face spacer, and the **x4** PTFE combs
(one small for the spool side, one large for the tool side). The other combs and spacers are only for 5–8 tools.
The quickest route is the ready-made project in [`plates/`](plates), which has exactly this set on 5 plates.

| Folder | Material | Layer | Notes |
|---|---|---|---|
| `01 Toolhead mount` | ASA/ABS | 0.12–0.2 mm, first layer 0.2 | Has built-in supports. Push them out with a 2 mm hex key through the 4 central MGN12 holes |
| `02 Rail mounts` | ASA/ABS | 0.2 | One of each (upper/lower × left/right) |
| `03 Bed spacers v2.0` | ASA/ABS | 0.2 | 4 round + 2 long. **The Max must use v2.0** (short Z rails). The STEP is still v1.0 |
| `04 Dock spacers` | ASA/ABS | 0.12–0.2 | One numbered spacer per tool, plus the Demon face spacer. Never scale them; sand or tape to adjust the fit. Printables has two different files with the same name, and both are included |
| `05 INDX LINK case` | PETG/ASA/ABS | 0.2 | Base v1.1, cover v1.2.1 and mount v1.3 suit production INDX LINK boards |
| `06 Rear PTFE holders` | PETG/ASA/ABS | 0.2–0.6 | Thread 1 and/or 2 |
| `07 Rear mountings - open frame` | PETG/ASA/ABS | 0.2–0.6 | Print **07 or 08**, not both |
| `08 Rear mountings - Sovol enclosure` | PETG/ASA/ABS | 0.2–0.6 | For the Sovol enclosure |
| `09 PTFE combs` | ASA/ABS | 0.2 | Small = spool side, **large** (120 %) = tool side. Pick the size for your tool count and test-print one first |
| `10 Belt helper` | ASA/ABS (PLA OK) | 0.2 | Holds the belts so you can cut them short when fitting the toolhead mount |
| `11 Z height shims - only if needed` | any | — | Set the thickness in the slicer and print 4 per adjustment. Write the thickness on each |

Left out on purpose (SV08 OG only, or superseded): `sv08-og-*`, `sv08-indx-mgn12-mount-v201`,
`sv08-bed-spacer-corner-x4-v11`, `sv08-og-9-tools-dock-spacers-small`, `link-mount-v12` / `link-cover-v11`
(early boards) and `demon-keyring`. Get those from the Printables page if you need them.
