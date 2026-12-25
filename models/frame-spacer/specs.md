# frame-spacer — Engineering Specifications

## Reference Inputs
- **Original STLs** (Thingiverse #5329020, `tmonnier`, CC-BY-NC):
  - [reference/spacer_9_front.stl](./reference/spacer_9_front.stl) (`207.52 x 10.00 x 97.46 mm`, `watertight=True`, `manifold=True`)
  - [reference/spacer_9_back.stl](./reference/spacer_9_back.stl) (**corrupted** in source archive: NaN/1e+38 coordinates, 70 components, non-manifold; `spacer_9_back` is the mirror of `spacer_9_front` per [photos/spacer_9_back.png](./photos/spacer_9_back.png))
- **Photos**: [photos/](./photos/) (`image1.jpg`–`image4.jpg`, `spacer_9_front.png`, `spacer_9_back.png`)
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 200 mm` usable Z, `0.4 mm` nozzle).
- **Material**: PETG or PLA.

## Design & Orientation
- `design.scad` rotates `spacer_9_front.stl` `90°` onto its `10.0 mm` flat side at `Z = 0.0 mm` (`207.52 x 97.46 x 10.0 mm`) for support-free printing.
- `spacer_9_back` is generated as a clean `mirror([1, 0, 0])` of `spacer_9_front` (watertight & manifold) instead of importing the corrupted `spacer_9_back.stl`.
- Supports `variant = "all"` (both front + back on one `207.52 x 204.92 x 10.0 mm` plate), `"front"`, and `"back"`.

## Verification Checklist
- [x] Reference STLs inspected (`spacer_9_front.stl` valid; `spacer_9_back.stl` confirmed corrupted and mirrored from `front`)
- [ ] Side-oriented `design.scad` built, validated, and visually inspected against `photos/`
- [ ] Legacy folder and broken `.zip` retired from `eval/bee stuff/`
