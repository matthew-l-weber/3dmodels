# fasttrack-hose-nozzle-holder — Engineering Specifications

## Reference Inputs
- **Target System**: Rubbermaid FastTrack Slatwall Panel (3 in / 76.2 mm groove pitch).
- **Use Case**: Slotted U-fork bracket for a watering hose spray nozzle / attachment (standard 3/4" GHT ~26.5 mm collar), with open drip clearance below and a side washer/adapter peg.
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle).
- **Material**: PETG recommended (outdoor/garage moisture and UV/heat resistance).

## Design Dimensions (mm)
| Feature | Dimension (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Shelf width x depth | 80.0 x 70.0 | +/- 0.3 | 6.0 mm thick horizontal fork |
| U-slot width x depth | 30.0 x 42.0 | +3.5 mm over 26.5 mm | Fits standard 3/4" garden hose threads & quick-connects |
| Backplate height | 60.0 | +/- 0.2 | 10.0 mm thick with 45-deg side gussets |
| Side washer peg | 6.0 dia x 16.0 | +/- 0.2 | Angled 45 deg upward on right cheek |
| FastTrack clip | 1x side-printed (25 mm) | +0.25 mm/side slip | Dovetail tenon (14->22 mm @ 45 deg, 4.0 mm deep) |

## Printability & Design Constraints
- **Print Orientation**: Multi-part plate at `Z = 0`:
  - Holder prints **upside-down** (`Z = 0` = top face of horizontal shelf), backplate rising in `+Z`, 45° side gussets, 45° side peg, and vertical `0°` overhang dovetail socket.
  - 1x FastTrack dovetail clip lies flat on its side (`Z = 0`) for continuous perimeter loops.
- **Minimum wall thickness**: >= 4.0 mm.
- **Maximum unsupported overhang**: <= 45 deg.

## Verification Checklist
- [ ] `stl_validate.py --allow-multi-part` passes (watertight, manifold, fits 220x220x200 mm usable Z, Z=0 grounded)
- [ ] Multi-angle render sheet inspected
