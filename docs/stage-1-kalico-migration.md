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

1. ☐ **Back up the host**: full archive of `/home/sovol`, systemd units and `/boot` config.
2. ☐ **Back up all three boards' firmware with an ST-Link** (STM32CubeProgrammer, full flash read). Sovol doesn't publish it.
3. ☐ **Work on a clone:** copy the stock eMMC onto a spare eMMC and keep the original untouched.
4. ☐ Update KIAUH (`firmware/kiauh`), then switch the Klipper repo to Kalico `main` (`firmware/kalico`).
5. ☐ Flash Kalico to `mcu` and `extra_mcu` over CAN with Katapult (`firmware/katapult`). Then decide on `buffer_mcu`.
6. ☐ Load the converted `config/printer.cfg` *(coming next)*.
7. ☐ Verify: homing, QGL, eddy calibration and Z offset, bed mesh, input shaper, PID, then a test print against a stock reference print.

## Going back to stock

The host can be restored from the step 1 backup. **The boards can't**, unless you have the step 2 ST-Link dumps.
