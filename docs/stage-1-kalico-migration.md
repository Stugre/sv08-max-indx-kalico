# Stage 1: stock SV08 Max → Kalico (stock toolhead)

**Goal:** the printer prints exactly as before, but on Kalico instead of Sovol's Klipper fork. INDX comes later.

> Draft. Each step is ticked off and corrected here as it's done on the real printer.

## The stock machine (as found)

| Item | Stock |
|---|---|
| Host | Sovol mainboard, Allwinner H616, Debian 11 "SPI-XI 2.3.3 Bullseye", kernel 5.16.17-sun50iw9 |
| Klipper | Sovol fork `d72bcbf-dirty`, cloned from Sovol's internal server (can't be downloaded again) |
| `mcu` (mainboard) | STM32H750, CAN |
| `extra_mcu` (toolhead) | STM32F103, CAN. Carries the LDC1612 eddy probe and the LIS2DW accelerometer |
| `buffer_mcu` (filament buffer) | STM32F103 |

## What doesn't carry over to Kalico

| Sovol feature | Where | Replacement plan |
|---|---|---|
| `M9928` homing command | `[homing_override]` | Rewrite homing for Kalico's standard `G28` and eddy homing |
| `[z_offset_calibration]` | Sovol module | Kalico `probe_eddy_current` + tap / Z-offset routine |
| `vir_contact_speed`, `eddy_retries`, `scan_overshoot` | eddy / bed_mesh / QGL options | Use Kalico's eddy probe options instead |
| `buffer_stepper` (filament buffer) | `buffer_stepper.cfg` | Lost on Kalico/mainline (known). Run without the buffer, or with a plain stepper macro |
| Power-loss resume (`plr.cfg`) | Sovol scripts | Lost. Possibly re-added later |
| Front touchscreen | `makerbase-client` | Stage 3 |

## Checklist

1. ☐ **Fresh host backup** once the printer is idle (`Backup-SV08.ps1 -Label before-kalico`): `/home/sovol`, systemd units and `/boot` config.
2. ☐ **Keep a stock eMMC untouched.** Run Kalico on a second eMMC and store the original.
3. ☐ **Board firmware.** Kalico replaces the firmware on the mainboard (STM32H750) and the toolhead board (STM32F103).
   - **With spare stock boards** (this build): no dump is needed. Label the spares "stock, don't flash".
   - **Without spares:** read each chip's flash with an ST-Link and STM32CubeProgrammer before flashing. If a chip is read-protected,
     don't change its protection settings (that wipes it). Rebuild Sovol's firmware from the backed-up `klipper` source and `.config*` instead.
4. ☐ Update KIAUH (`firmware/kiauh`), then switch the Klipper repo to Kalico `main` (`firmware/kalico`).
5. ☐ Flash Kalico to `mcu` and `extra_mcu` over CAN with Katapult (`firmware/katapult`). Then decide on `buffer_mcu`.
6. ☐ Load the converted `config/printer.cfg` *(coming next)*.
7. ☐ Verify: homing, QGL, eddy calibration and Z offset, bed mesh, input shaper, PID, then a test print against a stock reference print.

## Going back to stock

- **Host:** restore the step 1 backup, or refit the stored stock eMMC.
- **Boards:** fit the spare stock boards (or flash back the ST-Link dumps). Spare boards have their own CAN IDs, so update
  `canbus_uuid` under `[mcu]` and `[mcu extra_mcu]` (`canbus_query.py` finds them). Check in Mainsail that their firmware
  version matches what the host expects (stock here: mainboard `aeb4421`, toolhead `cc8afd8`).
