# Bill of materials: SV08 Max INDX conversion

Hardware for the **SV08 Max**, taken from 3DPrintDemon's integration guide (Printables, updated 23 Aug 2026).
Quantities are for one printer with a **4-tool INDX** (T0–T3) in the **Sovol enclosure**. Check the guide for the
SV08 OG.

## 15×15 extrusion (tool mounting rail)

You need **1 × 750 mm MakerBeamXL 15×15**, cut down to **590 mm** for the Max. (The 500 mm length is for the SV08 OG,
cut to 430 mm.) Allow for the saw kerf when you mark the cut.

| Where | Part | Price (checked 1 Dec 2026) |
|---|---|---|
| 🇬🇧 **Technobots (UK)** | [MakerBeamXL 750 mm black anodised, threaded](https://www.technobotsonline.com/makerbeam-xl-beams.html), part no. **4447-086** | **£8.68 inc VAT** (£7.23 ex), in stock |
| 🇳🇱 MakerBeam (EU, direct) | [750 mm 1p black MakerBeamXL](https://www.makerbeam.com/750mm-1p-black-makerbeamxl-15mmx15mm.html) | €7.90 + shipping from NL |

Technobots is the UK dealer listed on MakerBeam's own "where to buy" page. A 1000 mm length (4447-087, £13.52) also works
if the 750 mm is out of stock.

## Fasteners and other parts (SV08 Max)

| Qty | Part | Used for |
|---|---|---|
| 6 | M3 × 10 SHCS | Upper and lower 1515 mounts |
| 2 | M3 × 30 SHCS | Lower 1515 mounts |
| 4 | M4 × 50 SHCS | Lower 1515 mounts (replace the 4 gantry-to-front-Z-carriage bolts) |
| 10 | M3 nut | Upper and lower 1515 mounts |
| 4 | M4 nyloc nut | Lower 1515 mounts |
| 4 | M4 washer | Lower 1515 mounts |
| 2 | M3 heat-set insert 5×4 | Toolhead mount |
| 4 | M3 × 10 countersunk (CSK FH) | Toolhead mount |
| 9–10 m | Gates PowerGrip **LL-2GT-6** belt (6 mm) | Toolhead mount. The Max needs about 10 m, the OG about 5 m |
| 2 | M2 × 10 self-tapping | X endstop switch |
| 1 | Omron D2F-5 or D2F-5L microswitch | X endstop |
| 8 | M5 × 30 SHCS | Bed spacers v2.0 (underside, corner and centre) |
| 4 | M5 × 55 flat or button head | Bed spacers v2.0 (upper centre) |
| 7 | M3 heat-set insert 5×4 | INDX LINK case base and mount |
| 4 | M3 × 8–10 SHCS | INDX LINK case base |
| 4 | M3 × 30 SHCS | INDX LINK case lid |
| 3 | M3 × 5 SHCS | INDX LINK mount |
| 1 | PG7 cable gland with spiral strain relief | INDX LINK case lid |

Belt helper tool (optional): 12 × M3 heat-set inserts 5×4, 4 × M3 × 16–18, 4 × M3 × 30 and 4 × M3 × 10 SHCS.

Good quality **VHB tape** works as a stopgap for the PTFE mounts and the INDX LINK case on the back of the printer.

## Not in this list

- The **Bondtech INDX** kit itself, configured for **4 tools** (from Bondtech).
- **PTFE tube** for 4 tool paths (spool → rear holder → comb → tool).
- **Filament for the printed parts:** about 480 g of PC for the 4-tool set (see `print/plates`). ASA/ABS also works.
- **For stage 1:** either spare stock boards (mainboard, toolhead, buffer) **or** an **ST-Link V2** to back up Sovol's
  board firmware before flashing Kalico. Sovol doesn't publish that firmware.
