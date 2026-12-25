# vacuum-crevice-tip — Engineering Specifications

## Reference Inputs
- **Original STLs**:
  - [reference/original-crevice-tip-20240316.stl](./reference/original-crevice-tip-20240316.stl) (`38.0 x 37.99 x 206.95 mm`)
  - [reference/original-crevice-tip-20251130.stl](./reference/original-crevice-tip-20251130.stl) (`37.4 x 37.39 x 249.96 mm`)
- **Photos**: [photos/](./photos/)
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 200 mm` usable Z, `0.4 mm` nozzle).
- **Material**: PETG or PLA.

## Design & Orientation
- Both original STLs exceed the Ender 3 v2 `200 mm` usable Z safety limit (`206.95 mm` and `249.96 mm`).
- `design.scad` splits the `20251130` revision cleanly at `Z = 130.0 mm` into a 2-piece print plate (`Z_max = 130.0 mm`, `<= 200 mm` usable Z, `0%` overhang penalty) so both halves print upright without supports, and also provides `"20240316_split"` for the shorter revision.

## Verification Checklist
- [x] Both original STLs extracted to `reference/` (`watertight=True`, `manifold=True`)
- [ ] Split `design.scad` built, validated (`<= 200 mm` usable Z), and visually inspected
- [ ] Legacy crevice tip STLs/.pngs retired from `eval/`
