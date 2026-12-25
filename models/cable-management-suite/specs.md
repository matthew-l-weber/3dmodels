# cable-management-suite — Engineering Specifications

## Reference Inputs
A unified cable management suite consolidating 5 sources migrated from `eval/`:
1. **Spinny Cable Clip**: [reference/original-cable-clip-spinny.stl](./reference/original-cable-clip-spinny.stl) (`12.0 x 12.0 x 30.0 mm`, `1.267 cm³`)
2. **Cable Tie Holder (Thingiverse #4869616, `RoboticDreams`)**:
   - Parametric source: [reference/cable-tie-holder/cable_tie_holder_m3_3x2mm.scad](./reference/cable-tie-holder/cable_tie_holder_m3_3x2mm.scad)
   - STLs: `cable_tie_holder_m3_flathead_3x2mm.stl` (`12.7 x 8.5 x 6.7 mm`), `cable_tie_holder_m3_roundhead_3x2mm.stl` (`13.0 x 8.8 x 7.2 mm`)
3. **Customizable Cable Clip (Thingiverse #6433628)**:
   - Parametric source: [reference/customizable-clip/customizable-cable-clip.scad](./reference/customizable-clip/customizable-cable-clip.scad)
4. **Under Desk Cable Management (Thingiverse #6393037, `dsw73`)**:
   - `1_cable_holder_v5.stl` (`20.0 x 35.01 x 7.00 mm`)
   - `2_cable_holder_v5.stl` (`20.0 x 51.50 x 7.00 mm`)
   - `3_cable_holder_v5.stl` (`20.0 x 68.00 x 7.00 mm`)
   - `Power_strip_holder_v5.stl` (`25.0 x 83.50 x 47.50 mm`)
   - `Switch_Holder.stl` (`36.56 x 105.0 x 34.00 mm`)
5. **General Clips**:
   - [reference/original-clip-big.stl](./reference/original-clip-big.stl) (`58.98 x 19.0 x 10.0 mm`)
   - [reference/original-clip-small.stl](./reference/original-clip-small.stl) (`49.0 x 19.0 x 10.0 mm`)

## Target Printer & Constraints
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 200 mm` usable max Z, `0.4 mm` nozzle).
- **Material**: PETG or PLA.
- **Bed Grounding**: All parts in `design.scad` are normalized to `Z = 0.0 mm` and arranged cleanly inside `220 x 220 mm`.

## Verification Checklist
- [x] All 10 reference STLs validated (`watertight=True`, `manifold=True`, `Z = 0` grounded)
- [ ] Unified `design.scad` plate built, validated (`--allow-multi-part`), and visually inspected
- [ ] Legacy cable files, zips, and `Clip_big`/`Clip_small` retired from `eval/`
