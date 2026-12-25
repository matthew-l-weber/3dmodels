# mini-nuc-excluder — Engineering Specifications

## Reference Inputs
- **Originals (both preserved untouched in `reference/`)**:
  - Mini pattern: `mini-nuc-excluder.stl` (63 x 21 x 2 mm, 3332 tris, watertight, 1855.4 mm³) + `miniNucExcluder.scad` (crop script importing `/home/jaweber/Downloads/Bee_Queen_Excluder_20x20cm.stl` — dead absolute path on this machine, preserved as found)
  - Legacy pattern: `excluder.stl` (63 x 21 x 2 mm, 4608 tris, watertight, 1651.0 mm³) + `excluder.scad` (own parametric source; header credits "Open Mating Nuc, released to the Public Domain by Robert Niles")
- **Photos**: `photos/reference_original.png` (render of mini-pattern original), `photos/reference_original_excluder.png` (render of legacy original)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle)
- **Material**: PETG (hive use); PLA acceptable
- **Design**: Merged parametric rebuild — one plate, two slot patterns selected by `pattern_variant` (0 = mini default, 1 = legacy). Slot tables measured from mid-Z section loops of both original STLs (trimesh). Timeline from file mtimes: mini crop `.scad` 2025-04-14, mini STL exported 2025-04-21 02:23, legacy parametric `.scad` written minutes later 2025-04-21 02:28, legacy STL 2025-04-21 14:16 — i.e. the parametric version is a recreation of the crop pattern made the same day.

## Measured Comparison of the Two Originals
| Feature | Mini pattern (variant 0) | Legacy excluder (variant 1) |
| --- | --- | --- |
| Plate (X x Y x Z) | 63 x 21 x 2 | 63 x 21 x 2 (identical footprint) |
| Slots | 5, all full | 7: 5 full + 2 partial corner slots |
| Slot outer length | 19.3 mm (all) | 19.3 (×1), 21.3 (×4), 6.3 + 11.3 (partials) |
| Slot width | 4.43–4.45 mm | 4.33–4.44 mm (design: 4.3 cylinders + 2° tilt) |
| Slot angle / pitch | 39.5° / 10.0 mm | 39.1–39.8° / ~10 mm (hand-placed translates) |
| Volume (original STL) | 1855.4 mm³ | 1651.0 mm³ |
| Source | Crop of downloaded 200x200 excluder sheet | Own OpenSCAD (duplicate `cylinder(d=4.3,d=4.3,4)` typo preserved in reference) |

**Merge conclusion:** same plate, pitch, angle, and slot width — one part. The legacy recreation introduced errors vs the crop: middle slots 21.3 mm instead of 19.3 mm (cylinder separation 17 + d4.3 instead of ~15) and two extra partial corner slots. Default to the mini pattern; legacy kept as `pattern_variant=1` for fidelity. Rebuild volumes land within 1.3% of the originals (1839 vs 1855 mm³; 1630 vs 1651 mm³) using a unified 4.4 mm slot width.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Plate | 63 x 21 x 2 | +/- 0.2 | Both originals |
| Slot width | 4.4 | +/- 0.1 | Workers pass (~4.2+), queen excluded; matches both originals |
| Slot angle / pitch | 39.5° / 10.0 | +/- 0.5° / +/- 0.2 | Section-loop measurement |
| Variant slot tables | see `design.scad` | — | Centers measured per slot from section loops |

## Printability & Design Constraints
- Orientation: flat, plate down at Z = 0.0 mm — 0% overhang >45°, no supports
- Minimum wall: bridges between slots ~3.5 mm+ (as measured; >= 1.2 mm rule satisfied)

## Verification Checklist
- [x] `stl_validate.py` passes for both variants (watertight, manifold, fits bed, Z=0 grounded, 1 component)
- [x] Multi-angle renders + compares inspected against both original renders (`renders/design_compare.png`, `renders/legacy/design_legacy_compare.png`)
- [ ] Test-fit in the mini mating nuc (slot pattern vs frame/entrance fit is owner's proven geometry — preserved, not re-measured in hardware)
