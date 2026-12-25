# fasttrack-smoker-remote-tray — Engineering Specifications

## Reference Inputs
- **Target System**: Rubbermaid FastTrack Slatwall Panel (3 in / 76.2 mm groove pitch).
- **Use Case**: Shallow wall-mounted tray for a wireless smoker remote / meat thermometer, with a low front lip for easy grabbing and screen visibility, 6° back tilt, dust/drain relief slots, and a side charging-cable/lanyard notch.
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle).
- **Material**: PETG recommended (or PLA).

## Design Dimensions (mm)
| Feature | Dimension (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Overall width x depth | 100.0 x 56.0 | +/- 0.3 | 92.0 x 42.0 mm clear inner pocket |
| Backplate height | 60.0 | +/- 0.2 | 10.0 mm thick; houses vertical dovetail socket |
| Front lip height | 16.0 | +/- 0.2 | Low enough to read display and pinch remote out |
| Inner floor back tilt | 6.0 deg | +/- 0.5 deg | Exterior bottom flat at `Z = 0`; inner floor ramps toward back |
| Drain / dust slots | 2x (16.0 x 3.0 mm) | +/- 0.2 | Rear bottom corners for ash/dust cleanout |
| Cable / lanyard notch | 12.0 wide, down to Z=8 | +/- 0.2 | Right side wall |
| FastTrack clip | 1x side-printed (25 mm) | +0.25 mm/side slip | Dovetail tenon (14->22 mm @ 45 deg, 4.0 mm deep) |

## Printability & Design Constraints
- **Print Orientation**: Multi-part plate at `Z = 0`:
  - Tray prints **upright** on its flat bottom (`Z = 0`), with vertical walls and vertical `0°` overhang dovetail socket.
  - 1x FastTrack dovetail clip lies flat on its side (`Z = 0`) for continuous perimeter loops.
- **Minimum wall thickness**: >= 4.0 mm.
- **Maximum unsupported overhang**: <= 45 deg.

## Verification Checklist
- [ ] `stl_validate.py --allow-multi-part` passes (watertight, manifold, fits 220x220x200 mm usable Z, Z=0 grounded)
- [ ] Multi-angle render sheet inspected
