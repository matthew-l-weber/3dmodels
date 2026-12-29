# dryer-lint-vacuum-attachment

> Parametric remix of Printables #1576585 (Dryer Lint Vacuum Attachment) adapted for the Creality Ender 3 v2 (`220 x 220 x 250 mm` hardware; **`200 mm` usable max Z** with `50 mm` safety margin). Provides the original curved vacuum-hose elbow oriented flat at `Z = 0`, an **extended two-piece slip-fit straight wand** (`13.48 in` / `342.4 mm` assembled, **`+2.98 in`** longer than original), and a **two-piece slip-fit 45° angled wand** curving toward the wide flat face ~`2.0 in` (`50.8 mm`) from the nozzle tip (full original `10.50 in` / `266.7 mm` centerline length restored).

## Files
- [specs.md](./specs.md) — measured original dimensions, remix targets, tolerances, and checklist
- [design.py](./design.py) — parametric Python CAD script (`trimesh` + `manifold3d`) wrapping untouched reference STLs
- [reference/](./reference/) — untouched `original-dryer-lint-vacuum-attachment.3mf`, `original-wand.stl`, and `original-elbow.stl`
- [photos/](./photos/) — reference photos (`1000038867.webp`, `img_2225.webp`, `printables-thumbnail.png`)
- [renders/](./renders/) — multi-angle contact sheets and reference comparisons for all five parts
- [renders/dimensions.png](./renders/dimensions.png) — **general dimensions sheet** (assembled straight + 45° wands, flat cross-section, part extents)
- [dimensions.json](./dimensions.json) — curated panel/assembly/callout spec for `scripts/render_dimensions.py`
- [build/](./build/) — print-ready exported `.stl` files

## General Dimensions
![Dryer Lint Vacuum Attachment general dimensions](./renders/dimensions.png)

Key dimensions (mm / in): assembled straight wand `341.9` / `13.46` (`342.4` / `13.48` nominal before `0.50 mm` bed trim), 45° angled wand centerline reach `266.7` / `10.50`, flat wand section `36.99 × 15.24` / `1.46 × 0.600` (bore `31.94 × 10.16`, wall `2.54`), round socket `Ø37.19` / `1.46`. Regenerate with `/opt/cad-venv/bin/python scripts/render_dimensions.py models/dryer-lint-vacuum-attachment`.

## Verified Results
All five exports pass `scripts/stl_validate.py` under the **`200 mm` usable Z limit** (`250 mm` hardware minus `50 mm` safety margin) with **0 errors and 0 warnings** (`printable: true`, watertight, consistent winding, `manifold3d` `No error`, 1 component each, `Z = 0.0 mm` grounded):

| Output STL | Extents (`X x Y x Z` mm) | Margin below `200 mm` Z | Tris | Volume (`cm³`) | Solid PLA est. | Overhang >45° | Render |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [build/elbow.stl](./build/elbow.stl) | `71.80 x 37.51 x 107.57` | `92.43 mm` | 39,732 | 28.242 | ~35.02 g | 0.36% | [elbow_compare.png](./renders/elbow_compare.png) |
| [build/wand_split_base.stl](./build/wand_split_base.stl) | `37.19 x 37.19 x 171.45` | `28.55 mm` | 98,186 | 40.088 | ~49.71 g | 0.00% | [wand_split_base_compare.png](./renders/wand_split_base_compare.png) |
| [build/wand_split_tip.stl](./build/wand_split_tip.stl) | `38.10 x 15.24 x 195.95` | `4.05 mm` | 75,182 | 41.890 | ~51.94 g | 0.16% | [wand_split_tip_compare.png](./renders/wand_split_tip_compare.png) |
| [build/wand_45deg_base.stl](./build/wand_45deg_base.stl) | `37.19 x 37.19 x 158.35` | `41.65 mm` | 97,148 | 34.227 | ~42.44 g | 0.19% | [wand_45deg_base_compare.png](./renders/wand_45deg_base_compare.png) |
| [build/wand_45deg_tip.stl](./build/wand_45deg_tip.stl) | `37.64 x 48.36 x 124.58` | `75.42 mm` | 40,064 | 30.520 | ~37.84 g | 0.01% | [wand_45deg_tip_compare.png](./renders/wand_45deg_tip_compare.png) |

### Split-Joint Details
- **Extended straight wand (`wand_split_base.stl` + `wand_split_tip.stl`):**
  - Flush exterior seam (`dX = +0.000 mm`, `dY = +0.000 mm`) — zero lip to catch the lint slot.
  - Slip-fit clearance: `dX = +0.303 mm`, `dY = +0.300 mm` (`0.15 mm`/side); `25.0 mm` spigot engagement, `1.40 mm` wall, `0.60 mm` nose chamfer, `45°` internal transition ramp.
  - Male spigot sits on top of `wand_split_tip.stl` so airflow runs **tip → spigot → expanding base bore → elbow** with zero inward step.
  - Assembled length: **`342.40 mm` (`13.48 in`)** (`0.50 mm` bed-trim on nozzle tip for flat first layer).
- **45° angled wand (`wand_45deg_base.stl` + `wand_45deg_tip.stl`):**
  - Uses its own base (`wand_45deg_base.stl`) with the male spigot pointing **up** so both halves print upright with zero supports (since the angled tip cannot sit flat on the nozzle end).
  - Restores the full original **`266.70 mm` (`10.50 in`)** centerline reach, bending `45°` toward the wide flat side (`+Y`, `R_center = 30.0 mm`) `2.00 in` (`50.8 mm`) from the nozzle tip.
  - *Note:* Because the original flat wand tapers slightly widening toward the tip (`~0.85%` in X), the tapered bore inside `wand_45deg_tip.stl` widens slightly as you slide it deeper over the spigot — tape or glue the flush seam after seating.

## Recommended Ender 3 v2 Print Settings
- **Orientation:** Print every part as exported (flat base on `Z = 0.0 mm`, upright).
- **Supports:** None required (all parts `<= 0.36%` overhang >45°).
- **Adhesion:** **`10 mm` outer brim** recommended (matches original 3MF `brim_width = 10` for tall narrow tubes on a moving bed).
- **Layer height / walls / infill:** `0.20 mm` layers, `3` perimeters (`1.2 mm`; spigot prints ~3.5 perimeters solid), `15–20%` infill.
- **Material:** PLA (matches original 3MF) or PETG (preferred for toughness / slightly warmer dryer area).
- **Assembly:** Seat each wand tip flush against its base shoulder; wrap the seam with electrical/duct tape or bond with CA glue/epoxy. Both bases retain the original round socket with 3× 120° axial friction ribs that mate onto `elbow.stl`.

## AI Provenance
- Designed with: Gemini Helium (High)
- Date: 2026-12-21 (updated 2026-12-22 for 2-piece 45° wand & 200 mm usable Z rule; 2026-12-29 added dimensioned render sheet)

## References
- Source model: https://www.printables.com/model/1576585-dryer-lint-vacuum-attachment — License: not recorded in repo (no license field in the preserved 3MF metadata; verify on the model page before redistributing)
- Downloaded source archive: `reference/original-dryer-lint-vacuum-attachment.3mf` (SHA-256 `3f97403249a5ea7da8edfa0d6e64608757847bf46a0b10752b15253df236ff79`)
- Extracted untouched STLs: `reference/original-wand.stl`, `reference/original-elbow.stl`
- Reference photos: `photos/1000038867.webp`, `photos/img_2225.webp`, `photos/printables-thumbnail.png`
- FDM design rules: `.agents/skills/cad-to-stl/references/fdm-design-rules.md`
