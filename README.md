# Sovol SV08 Max → Kalico → Bondtech INDX

A worked, documented conversion of a stock **Sovol SV08 Max** to **[Kalico](https://github.com/KalicoCrew/kalico)**
firmware and then to a **4-tool [Bondtech INDX](https://www.bondtech.se/indx-by-bondtech/)** toolchanger
(T0–T3), fitted inside the **Sovol enclosure**. It's done in three stages, and each stage is checked on the printer
before the next starts.

| Stage | What | Status |
|---|---|---|
| 1 | Migrate the stock SV08 Max (stock toolhead) from Sovol's Klipper fork to Kalico and confirm everything works | 🟡 Preparing: sources and backups ready, config conversion in progress |
| 2 | Fit the INDX and update the Kalico config and macros for it | ⚪ Not started: printed parts and hardware listed here |
| 3 | Get the original front touchscreen working with Kalico + INDX | ⚪ Parked |

> **Status:** nothing in `config/` has been run on a printer yet. This README is updated as each stage is tested.
> Use it at your own risk, and back up your printer first (see [docs/stage-1-kalico-migration.md](docs/stage-1-kalico-migration.md)).

## The print set at a glance

![SV08 Max INDX 4-tool print set: 5 plates, 30 parts](print/plates/renders/all-plates.png)

Full parts list and print settings: [print/plates](print/plates).

## What's in this repo

| Folder | Contents |
|---|---|
| [`print/plates/`](print/plates) | **Print-ready Bambu Studio project: every part for the 4-tool build on 5 plates** (about 21 h, 480 g of PC), with shrinkage compensation and previews |
| [`print/`](print) | Every SV08 **Max** INDX part as separate STLs, in fitting order (including the 5–8 tool combs and spacers). See [print/PRINT-NOTES.md](print/PRINT-NOTES.md) |
| [`cad/`](cad) | STEP files for the same parts, for remixing |
| [`firmware/`](firmware) | Git submodules pinned to the exact versions used: Kalico, Katapult, KIAUH and Bondtech's INDX repo |
| [`docs/`](docs) | Step-by-step notes for each stage |
| [`BOM.md`](BOM.md) | Hardware to buy, including **UK sources** for the 15×15 extrusion |

Clone with the firmware included:

```bash
git clone --recurse-submodules https://github.com/Stugre/sv08-max-indx-kalico.git
```

## Credits

- **Printed parts and STEP files:** [3DPrintDemon](https://github.com/3DPrintDemon), from *Official INDX Sovol SV08 OG &
  SV08 Max Integrations* and *Bondtech INDX Belt Helper Tool* on Printables. Both are published under **GPL-3.0** and
  are redistributed unchanged here under that licence. Please support the designer (Patreon / Demon Discord, linked
  from the Printables pages).
- **INDX:** Bondtech AB ([BondtechAB/INDX](https://github.com/BondtechAB/INDX)).
- **Firmware:** the Kalico, Katapult and KIAUH projects. They're included as submodules under their own licences.

## Licence

GPL-3.0 (see [LICENSE](LICENSE)), matching the printed-part designs. Submodules keep their own licences.
