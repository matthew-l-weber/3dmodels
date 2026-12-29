---
inclusion: always
---

# 3D STL Development Steering

Follow the workspace rules in [AGENTS.md](../../AGENTS.md) and the full workflow skill in [.agents/skills/cad-to-stl/SKILL.md](../../.agents/skills/cad-to-stl/SKILL.md).

## Non-Negotiables
- Never emit raw STL triangle meshes; always write parametric `Build123d` (`design.py`) or `OpenSCAD` (`design.scad`) code.
- Always scaffold new parts with `make new NAME=<part-name>` under `models/<part-name>/`.
- Always run `make cad FILE=...`, `make scad FILE=...`, and `make test` inside the devcontainer (prefix with `devcontainer exec --workspace-folder . ` when running from the host) so `openscad`, `/opt/cad-venv`, `scripts/stl_validate.py`, and `scripts/render_views.py` run cleanly without skipping container tests. Boot with `HOST_UID="$(id -u)" HOST_GID="$(id -g)" devcontainer up --workspace-folder .` (once: `bash .devcontainer/host-init.sh`); watch `tail -f ~/agent-stack/logs/egress.jsonl` and adjust the egress whitelist via `AGENT_ALLOW_HOSTS` / `ALLOW_HOSTS` in `.devcontainer/docker-compose.yml` (agent runbook: `.devcontainer/README.md`).
- Always open and visually inspect `renders/*_compare.png` (or `renders/*_sheet.png` when `--no-compare` is used or no photo exists) against the reference `photos/` and `specs.md` dimensions before finalizing.
- Always generate and visually inspect a single general-dimensions render `renders/dimensions.png` via `make dimensions MODEL=models/<part-name>` (`scripts/render_dimensions.py`, optionally curated with `dimensions.json`), and link it in `README.md`.
- Design for the **Creality Ender 3 v2** (`220 x 220 x 250 mm`, `50 mm` Z safety margin → **`200 mm` usable max Z**, `0.4 mm` nozzle) unless the user specifies another printer.
- Always keep a current `README.md` in each `models/<part-name>/`: model overview with markdown links to `specs.md`, CAD source, `photos/`, `renders/`, and `build/` outputs, an **AI provenance** line (assistant/model identity + date), and a **References** list of every product page, datasheet, and local STL/photo used.
- When migrating an existing `.stl`, keep the untouched original as `models/<part-name>/reference/original-<part-name>.stl` and cite it in the model `README.md`.
- Always cite third-party inputs (author, source URL, verbatim bundle license) in the model `README.md` References (texts kept in `reference/`) or the `old_ref_models/README.md` provenance table.
