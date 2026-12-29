# dyson-v10-magnet-bumper

Two-piece, side-printed **clip-on magnetic bobby-pin trap** for a **Dyson Cyclone V10 Torque Drive / Motorbar** cleaner head. Each 110 mm C-clip module snaps over the front bumper lip and carries a forward, top-loaded tray for potted scrap magnets; a 1.2 mm tray floor and 45° leading wiper keep the tray capture surface 3.0 mm above the floor (magnets seat 4.2 mm up) so steel bobby pins stick to the tray underside *before* reaching the brush roll, wand, or cyclone. Two modules straddle the center suction slider (~36 mm gap), and pins are removed by wiping the tray underside or peeling off a strip of painter's tape.

> **Status: experimental / test-fit required.** The V10 front lip dimensions are assumed, not measured. Print `build/design_test_slice.stl` first and tune the `/* [Assumed V10 head] */` and `/* [Clip fit] */` parameters before committing to the full modules.

## Files
- [specs.md](./specs.md) — assumed vs. parametric dimensions, magnet potting and cleanout guidance, verification checklist
- [design.scad](./design.scad) — parametric OpenSCAD source with Customizer section headers and `-D` overrides (all dimensions in mm)
- [photos/](./photos/) — reserved for owner's caliper/scale photo of the V10 front lip (empty for now)
- [renders/](./renders/) — multi-angle contact sheets for the full module and test slice
- [build/design.stl](./build/design.stl) — 110 mm clip module (`.3mf` also in [build/design.3mf](./build/design.3mf)); print **2 copies**
- [build/design_test_slice.stl](./build/design_test_slice.stl) — 15 mm fit-test slice (`-D module_length=15.0`)

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `23.10 x 15.10 x 110.00 mm` (`design.stl`), `23.10 x 15.10 x 15.00 mm` (`design_test_slice.stl`)
- **Validation**: `printable: true`, `1` component, `watertight: true`, winding consistent, `manifold3d` No error, `Z = 0.0` grounded (`80.49 mm²` bed contact), `0.0%` overhang > 45°
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (lying on its flat `Z = 0` side face; extrusion axis vertical on the bed)
  - **Material**: PETG for snap-fit flex; PLA fine for the 15 mm test coupon
  - **Layer height**: `0.20 mm` (3 layers = 1.2 mm tray floor)
  - **Walls / Perimeters**: `4` (`1.6 mm`) for continuous loops around the C-clip arms
  - **Infill**: `30%` Gyroid or Grid
  - **Supports**: None
  - **Brim**: Small brim recommended for the 110 mm tall modules (bed contact ~80 mm²)
- **Assembly**: Pot scrap magnets in the open tray with 5-minute epoxy (optional tin-can steel keeper strip on top to direct flux downward). Slide each module onto the front bumper lip from the rear until the lip front seats against the spine; leave ~36 mm clear at the center suction slider. Set `jaw_interference = 0` in `design.scad` if the snap is too stiff.

## AI Provenance
- Designed with: OpenCode (Hy4.1 flash Free), 2026-12-28, from the owner's Gemini brainstorm notes

## References
- Owner-supplied brainstorm conversation with Gemini (2026-12-28) — concept selection (clip-on magnetic bumper, Torque Drive / Motorbar head, scrap magnets, test slice); no dimensions were taken as verified.
- No third-party STL, SCAD, SVG, photo, or datasheet was used for geometry or measurements.
