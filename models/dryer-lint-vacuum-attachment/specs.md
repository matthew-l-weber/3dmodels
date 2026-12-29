# dryer-lint-vacuum-attachment — Engineering Specifications

## Reference Inputs
- **Source URL**: https://www.printables.com/model/1576585-dryer-lint-vacuum-attachment
- **Original 3MF**: `reference/original-dryer-lint-vacuum-attachment.3mf` (SHA-256 `3f97403249a5ea7da8edfa0d6e64608757847bf46a0b10752b15253df236ff79`)
- **Extracted untouched STLs**:
  - `reference/original-wand.stl` (Object 1 `None_1`, `38.10 x 37.19 x 266.70 mm`, 185,410 tris)
  - `reference/original-elbow.stl` (Object 2 `None_1_2`, `68.02 x 37.51 x 112.04 mm`, 39,732 tris)
- **Photos**:
  - `photos/1000038867.webp` — assembled attachment showing wide flat wand side + elbow
  - `photos/img_2225.webp` — assembled attachment showing narrow side profile + hose fit
  - `photos/printables-thumbnail.png` — original Prusa Core One plate orientation extracted from 3MF metadata
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 250 mm` hardware; **`200 mm` usable max Z** with `50 mm` safety margin, `0.4 mm` nozzle)
- **Material**: PLA or PETG (original 3MF used PLA, `0.2 mm` layer height, 3 perimeters, `15%` infill, `10 mm` brim)

## Measured Original Dimensions (mm)
Measurements taken from `reference/original-wand.stl` (in raw coordinates: `z = +133.35` is round socket bottom, `z = -133.35` is flat nozzle tip).

| Feature | Measured (mm) | Notes |
| --- | --- | --- |
| Original wand length (Z) | `266.70` (`10.50 in`) | Exceeds Ender 3 v2 `250 mm` Z limit |
| Round socket outer diameter | `37.19` (bottom) -> `36.28` (`27 mm` up) | Slight friction-fit taper (~1 deg half-angle) |
| Round socket inner radius | `15.67` -> `15.22` (base); `15.45` at 3 ribs | Three 120°-spaced axial friction ribs (`90°`, `210°`, `330°`, `0.38 mm` tall) |
| Round-to-flat transition | `~17 mm` (`z_print = 28..45 mm`) | Smooth loft from circular socket to rounded-rect wand |
| Flat wand outer depth (Y) | `15.24` (`0.600 in`) | Constant along flat section |
| Flat wand inner depth (Y) | `10.16` (`0.400 in`) | Constant along flat section (`2.54 mm` / `0.100 in` wall) |
| Flat wand outer width (X) | `36.22` (base) -> `38.10` (`1.500 in`, tip) | Linear taper `~0.0085 mm/mm` widening toward nozzle tip |
| Flat wand mid cross-section (`z_raw = 0`) | `36.99 x 15.24` out / `31.94 x 10.16` in | Outer corner `R ≈ 4.25 mm`; wall `2.54 mm` |
| Nozzle tip chamfer | `1.35 mm` (`z_raw = -133.35..-132.0`) | Smooth edge chamfer at tip |
| Original elbow raw bbox | `68.02 x 37.51 x 112.04` | Printed upright on flat hose end using 3MF build transform |

## Remix Requirements & Parametric Targets
1. **`elbow.stl`**: Original elbow oriented from 3MF build transform with flat bottom resting at `Z = 0.0 mm`.
2. **Extended + Split Straight Wand (`wand_split_base.stl` + `wand_split_tip.stl`)**:
   - **Total assembled length**: `342.90 mm` (`13.50 in`) — **`+76.20 mm` (`+3.00 in`)** longer than the original `10.50 in` wand.
   - **Split plane**: Exact midpoint `171.45 mm` exposed per half (`38.10 mm` straight extension added to each original half at `z_raw = 0` so the mating interface uses the exact `z_raw = 0` cross-section).
   - **Joint design (flush exterior, slip-fit male spigot)**:
     - Female end on top of `wand_split_base.stl` (unmodified internal bore `31.94 x 10.16 mm`, `0.5 mm x 45°` lead-in chamfer).
     - Male spigot protruding `25.0 mm` from top of `wand_split_tip.stl` (printed nozzle-tip down so shoulder faces UP and needs zero supports).
     - Slip clearance: `0.30 mm` diametral (`0.15 mm` per side) for snug hand slip-fit suitable for tape or glue.
     - Spigot wall thickness: `1.40 mm` (`>= 1.2 mm` min wall; 3.5 perimeters at `0.4 mm` nozzle) with smooth internal `45°` transition ramp from the full wand bore.
     - Airflow runs **tip -> spigot -> expanding base bore -> elbow -> vacuum**, eliminating any internal lip that could catch lint.
     - Exterior seam is **100% flush** (`36.99 x 15.24 mm`) so nothing snags inside the dryer lint slot.
3. **45° Angled Wand — Two-Piece Split (`wand_45deg_base.stl` + `wand_45deg_tip.stl`)**:
   - **Split plane**: Original midpoint `z_print = 133.35 mm` (`z_raw = 0`) so both pieces fit comfortably under the `200 mm` usable Z limit.
   - **Male spigot** (`25.0 mm` tall, `1.40 mm` wall, `0.15 mm`/side clearance, `45°` internal ramp) sits on top of `wand_45deg_base.stl` (`158.35 mm` tall) so `wand_45deg_tip.stl` (`124.58 mm` tall) prints flat-end-down with zero supports.
   - Curves **45° toward the wide flat side (`+Y` direction, Y-Z plane)** about **`2.0 in` (`50.8 mm`)** from the nozzle tip.
   - Smooth sweep radius `R_center = 30.0 mm` (`R_inner = 22.38 mm`, `R_outer = 37.62 mm`) so wall curvature is gradual and self-supporting.
   - Restores the full original **`266.70 mm` (`10.50 in`)** centerline length (no stem trimming needed once split).
   - Preserves the exact original round socket with 3 friction ribs and smooth round-to-flat transition at `Z = 0`.
   - Maximum overhang on bend & angled tip is `<= 45°` (`0.01%` >45° on `wand_45deg_tip.stl`).

## Printability & Design Constraints
- Minimum wall thickness: `>= 1.2 mm` (original wall `2.54 mm`; spigot wall `1.40 mm`).
- Maximum unsupported overhang: `<= 45 deg`.
- Bed contact: Flat base resting on `Z = 0.0 mm`.
- Recommended Ender 3 v2 brim: `10 mm` (tall narrow tubes on bed-slinger).
- Slip-fit clearance: `0.30 mm` total (`0.15 mm` per side).

## Verification Checklist
- [x] `stl_validate.py` passes on all 5 built STLs (watertight, manifold, fits `220 x 220 x 200 mm` usable Z, `Z=0` grounded, 0 warnings)
- [x] Multi-angle render sheets & comparison images inspected visually against `photos/`
- [x] `renders/dimensions.png` general-dimensions sheet generated by `scripts/render_dimensions.py` (curated via `dimensions.json`) and visually inspected
- [x] Models directory `models/README.md` updated with new row
