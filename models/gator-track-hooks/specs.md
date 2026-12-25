# gator-track-hooks — Engineering Specifications

## Reference Inputs
- **Original STLs**:
  - [reference/original-gt-single-hook-flat.stl](./reference/original-gt-single-hook-flat.stl) (`18.0 x 88.84 x 50.54 mm` upright)
  - [reference/original-gt-single-hook-flat-half.stl](./reference/original-gt-single-hook-flat-half.stl) (`18.0 x 38.33 x 50.14 mm` upright)
  - [reference/original-gt-single-hook-thick.stl](./reference/original-gt-single-hook-thick.stl) (`18.0 x 88.84 x 50.09 mm` upright)
- **Target System**: Rubbermaid Gator / FastTrack rail system.
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle).
- **Material**: PETG recommended (for flexural strength on rail clips).

## Design & Orientation
- The raw reference STLs were exported upright with `Z_min = -11.7 / -12.1 mm` and `17%–24%` > 45° overhangs.
- `design.scad` rotates all three hooks `90°` onto their `18.0 mm` flat side on `Z = 0.0 mm` so perimeter loops wrap continuously around the Gator track latch and hook profile (zero supports, maximum strength).
- `variant = "all"` lays out the complete 3-hook set on a single bed; `"flat"`, `"flat_half"`, and `"thick"` export individual hooks.

## Verification Checklist
- [x] Original STLs copied to `reference/` and validated (`watertight=True`, `manifold=True`)
- [ ] Side-oriented `design.scad` set + individual variants built, validated, and visually inspected
- [ ] Legacy `GT_*.stl` files retired from `eval/`
