---
inclusion: always
---

# 3D STL Development Steering

Follow the workspace rules in [AGENTS.md](../../AGENTS.md) and the full workflow skill in [.agents/skills/cad-to-stl/SKILL.md](../../.agents/skills/cad-to-stl/SKILL.md).

## Non-Negotiables
- Never emit raw STL triangle meshes; always write parametric `Build123d` (`design.py`) or `OpenSCAD` (`design.scad`) code.
- Always scaffold new parts with `make new NAME=<part-name>` under `models/<part-name>/`.
- Always run `make cad FILE=...`, `make scad FILE=...`, and `make test` inside the devcontainer (prefix with `devcontainer exec --workspace-folder . ` when running from the host) so `openscad`, `/opt/cad-venv`, `scripts/stl_validate.py`, and `scripts/render_views.py` run cleanly without skipping container tests.
- Always open and visually inspect `renders/*_compare.png` (or `renders/*_sheet.png` when `--no-compare` is used or no photo exists) against the reference `photos/` and `specs.md` dimensions before finalizing.
- Design for the **Creality Ender 3 v2** (`220 x 220 x 250 mm`, `0.4 mm` nozzle) unless the user specifies another printer.
