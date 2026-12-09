# queen-cage-1-0 — Engineering Specifications

## Reference Inputs
- **Original**: `queen cage 1.0.STL` at repo root (25.4 x 17.7 x 50.8 mm, watertight, 1 component, Tinkercad-style origin; sibling `queen cage 1.0 female text spike.STL` not yet migrated)
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (apiary use); PLA acceptable
- **Design**: Parametric rebuild of a barred queen introduction cage: 1 x 0.5 x 2 in body, 4-slot barred faces, front access door with twin prongs, vented top. All dims ray-measured from the original mesh (see Approximations).

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Body W x D x H | 25.4 x 12.7 x 50.8 | +/- 0.2 | Ray-measured; exact 1 x 0.5 x 2 in |
| Prongs tip Y | 17.7 | +/- 0.3 | Overall depth incl. prongs; purpose unconfirmed |
| Walls / floor / top | 2.0 | +0.2 / -0.0 | Side walls ray-measured 2.0; back bars ~1.6 unified to 2.0 |
| Face bars (3 per face) | 1.6 wide | +/- 0.15 | Front/back at x centers 7.7 / 12.7 / 17.7 |
| Face slots (4 per row) | 3.4 wide | +/- 0.2 | Confine workers (pass at ~4.2+) |
| Side frames / bar / slots | 2.3 / 1.7 / 3.2 | +/- 0.2 | 2 slots per side section, 1 middle bar |
| Bottom / mid / top rails | 4.0 / 2.5 / 3.5 zone | +/- 0.3 | Slot rows ~12.8 tall |
| Front door opening | 18.4 x 12.8 | +/- 0.5 approx | Between mid rails; extent estimated |
| Top vents (x2) | 8.0 x 2.4 | +/- 0.5 approx | Placement estimated (probes + top view) |
| Prongs (x2) | r 1.5 x 5.0 long | +/- 0.3 approx | At x 1.75 / 23.65, z 25.0; shape estimated |

## Approximations (deviations from original possible)
- Top vent slot exact placement; front door exact extent; prong cross-section (modeled round); uniform 2.0 walls (back bars ~1.6 in original); side pattern symmetrized.

## Printability & Design Constraints
- Minimum wall thickness: >= 1.2 mm (bars 1.6-1.7, walls 2.0)
- Print lying on its BACK face (slots/door print in-plane, prongs vertical, no long bridges); as-modeled standing orientation needs supports under the door lintel
- Bed contact: largest flat face at Z = 0.0 mm in print orientation
- Slicer starting point: 0.2 mm layers, 3 walls, 15% infill, no supports in back-down orientation

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + compare against original render inspected
- [x] Bar gaps verified < 4.2 mm (3.4 face / 3.2 side by construction)
