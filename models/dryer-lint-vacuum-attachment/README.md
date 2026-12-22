# dryer-lint-vacuum-attachment

> Parametric remix of Printables #1576585 (Dryer Lint Vacuum Attachment) adapted for the Creality Ender 3 v2 (`220 x 220 x 250 mm`). The original `10.5 in` (`266.7 mm`) wand exceeds the Ender 3 v2's `250 mm` Z limit, so this collection provides the original curved vacuum-hose elbow oriented flat at `Z = 0`, an **extended two-piece slip-fit straight wand** (`13.48 in` / `342.4 mm` assembled, **`+2.98 in`** longer than original, with a flush exterior seam and internal lint-safe male spigot), and a **one-piece 45° angled wand** curving toward the wide flat face ~`2.0 in` (`50.8 mm`) from the nozzle tip (`244.17 mm` tall, fits in one piece).

## Files
- [specs.md](./specs.md) — measured original dimensions, remix targets, tolerances, and checklist
- [design.py](./design.py) — parametric Python CAD script (`trimesh` + `manifold3d`) wrapping untouched reference STLs
- [reference/](./reference/) — untouched `original-dryer-lint-vacuum-attachment.3mf`, `original-wand.stl`, and `original-elbow.stl`
- [photos/](./photos/) — reference photos (`1000038867.webp`, `img_2225.webp`, `printables-thumbnail.png`)
- [renders/](./renders/) — multi-angle contact sheets and reference comparisons for all four parts
- [build/](./build/) — print-ready exported `.stl` files

## Verified Results
All four exports pass `scripts/stl_validate.py` with **0 errors and 0 warnings** (`printable: true`, watertight, consistent winding, `manifold3d` `No error`, 1 component each, `Z = 0.0 mm` grounded, fits `220 x 220 x 250 mm`):

| Output STL | Extents (`X x Y x Z` mm) | Tris | Volume (`cm³`) | Solid PLA est. | Overhang >45° | Render |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| [build/elbow.stl](./build/elbow.stl) | `71.80 x 37.51 x 107.57` | 39,732 | 28.242 | ~35.02 g | 0.36% | [elbow_compare.png](./renders/elbow_compare.png) |
| [build/wand_split_base.stl](./build/wand_split_base.stl) | `37.19 x 37.19 x 171.45` | 98,186 | 40.088 | ~49.71 g | 0.00% | [wand_split_base_compare.png](./renders/wand_split_base_compare.png) |
| [build/wand_split_tip.stl](./build/wand_split_tip.stl) | `38.10 x 15.24 x 195.95` | 75,182 | 41.890 | ~51.94 g | 0.16% | [wand_split_tip_compare.png](./renders/wand_split_tip_compare.png) |
| [build/wand_45deg.stl](./build/wand_45deg.stl) | `37.50 x 59.34 x 244.17` | 130,234 | 58.805 | ~72.92 g | 2.37% | [wand_45deg_compare.png](./renders/wand_45deg_compare.png) |

### Verified Split-Joint Fit (`wand_split_base.stl` + `wand_split_tip.stl`)
- Exterior seam delta: `dX = +0.000 mm`, `dY = +0.000 mm` (100% flush — zero external lip to catch lint slot)
- Slip-fit clearance (total): `dX = +0.303 mm`, `dY = +0.300 mm` (`0.15 mm` per side)
- Male spigot: `25.0 mm` engagement length, `1.40 mm` wall thickness, `0.60 mm` lead-in chamfer, internal `45°` transition ramp
- Assembled wand length: **`342.40 mm` (`13.48 in`)** — `+75.70 mm` (`+2.98 in`) longer than original (`0.50 mm` bed-trim on nozzle tip for flat first layer)
- Airflow direction: **tip → spigot → expanding base bore → elbow → vacuum** (no internal step facing lint)

## Recommended Ender 3 v2 Print Settings
- **Orientation**: Print every part as exported (flat base on `Z = 0.0 mm`, upright).
- **Supports**: None required (all parts `<= 2.37%` overhang >45°; original 3MF enabled supports only as precaution).
- **Adhesion**: **`10 mm` outer brim** recommended (matches original 3MF `brim_width = 10` for tall narrow tubes on a moving bed).
- **Layer height / walls / infill**: `0.20 mm` layers, `3` perimeters (`1.2 mm`; spigot prints ~3.5 perimeters solid), `15–20%` infill.
- **Material**: PLA (matches original 3MF) or PETG (preferred for toughness / slightly warmer dryer area).
- **Assembly**: Slide `wand_split_tip.stl` spigot fully into `wand_split_base.stl` until flush; wrap with electrical/duct tape or bond with CA glue/epoxy. Both wands retain the original round socket with 3× 120° axial friction ribs that mate onto `elbow.stl`.

## AI Provenance
- Designed with: Gemini Helium (High)
- Date: 2026-12-21

## References
- Source model: https://www.printables.com/model/1576585-dryer-lint-vacuum-attachment
- Downloaded source archive: `reference/original-dryer-lint-vacuum-attachment.3mf` (SHA-256 `3f97403249a5ea7da8edfa0d6e64608757847bf46a0b10752b15253df236ff79`)
- Extracted untouched STLs: `reference/original-wand.stl`, `reference/original-elbow.stl`
- Reference photos: `photos/1000038867.webp`, `photos/img_2225.webp`, `photos/printables-thumbnail.png`
- FDM design rules: `.agents/skills/cad-to-stl/references/fdm-design-rules.md`
