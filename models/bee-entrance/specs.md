# bee-entrance — Engineering Specifications

## Reference Inputs
- **Originals**: `Bee.stl` (194.68 x 127.98 x 52), `Bee1.stl` (180.07 x 76.17 x 52), `Bee_Entrance.stl` (180 x 52 x 76) at repo root — all watertight, all 2662 tris / 1323 verts; see `reference/`
- **Photos**: `photos/reference_original.png` (Bee1 render: flat grounded orientation)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (hive entrance hardware); PLA acceptable
- **Design**: ONE model for the trio — same design with per-size feature tuning (see below). Each `source_variant` imports its OWN original for exact fidelity: 0 = Bee1 flat (default), 1 = Bee flat, 2 = Bee_Entrance rotated flat. All grounded.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Bee1 (default) | 180.071 x 76.168 x 52 | +/- 0.3 | Own original, shifted +93.13/+44.84 to positive octant |
| Bee variant | 194.684 x 127.98 x 52 | +/- 0.3 | Own original, shifted +100.44/+70.74 to positive octant |
| Bee_Entrance variant | 180 x 76 x 52 flat | +/- 0.3 | Rotated flat + grounded |
| Base plate + V tunnel + slot + 4 holes | as imported | — | Byte-identical tessellation to originals |

## Trio Resolution (verified in-devcontainer)
- All three share 2662 tris / 1323 verts and one design, BUT normalized comparison shows only 59% vertex overlap — per-size feature tuning, NOT pure scalings (user's "just sizing" memory was close).
- So each variant imports its own original file for exactness; no scaled approximations.

## Printability & Design Constraints
- Orientation: flat (plate down) at Z = 0.0 mm — no supports
- Slicer starting point: 0.2 mm layers, 3 walls, 20% infill, brim on the large plate, no supports
- Other variants: `openscad --export-format binstl -o build/design_bee.stl -D source_variant=1 design.scad` (and `_beeentrance` with `=2`), then validate + render each against its own photo

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [ ] Multi-angle render sheet + compare against Bee1 render inspected
- [ ] Bee-size variant built with `-D` flag and validated
