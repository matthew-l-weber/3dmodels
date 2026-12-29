# AGENTS.md — 3D Models / Parametric CAD

## What this repo is
Parametric CAD and 3D-print models for beekeeping/mechanical parts targeting a **Creality Ender 3 v2**. The authoritative artifact is parametric source (`design.scad` by default, `design.py` Build123d when STEP/fillets are needed), never raw STL triangles. `old_ref_models/` holds unmigrated legacy files; `models/<slug>/reference/original-*.stl` holds untouched inputs for migrated models.

## Non-negotiables
- Never hand-edit or generate raw `.stl` triangle coordinates. Always modify parametric source and re-export.
- To modify an existing/Tinkercad STL: copy it to `models/<slug>/reference/original-<name>.stl`, then wrap it with OpenSCAD `import(..., convexity=10)` or `trimesh` + `manifold3d`. Do not alter the original.
- Cite every third-party input (STL/SCAD/SVG/photo/datasheet): author + source URL + verbatim license from the bundle `README.txt`/`LICENSE.txt` — in `models/<slug>/README.md` References (texts kept in `reference/`), or the `old_ref_models/README.md` provenance table (which drops bundle zips/images/texts; re-download the deed if ever needed).
- Every model under `models/<slug>/` needs `specs.md`, a complete `README.md` (files, verified dims/status, AI provenance, references), `photos/`, `renders/`, and `build/`.
- For web/product-page-based parts, save downloaded reference images under `photos/` and record the product URL in `specs.md`/`README.md`; do not depend on the live page later.
- Run validation/rendering inside the devcontainer and **visually inspect** `renders/design_compare.png` (or `design_sheet.png`) against `photos/` and `specs.md` before declaring a model ready.
- Add/update the model row in `models/README.md` when creating a model; `make new` does not do this.

## Commands
From the host (one-time sandbox setup, then boot; the container may not be running until `devcontainer up`):
```bash
bash .devcontainer/host-init.sh   # once: installs ~/agent-stack proxy + allowlist + audit log (outside the repo)
HOST_UID="$(id -u)" HOST_GID="$(id -g)" devcontainer up --workspace-folder .
tail -f ~/agent-stack/logs/egress.jsonl   # watch proxied ALLOW/DENY live
devcontainer exec --workspace-folder . make help
devcontainer exec --workspace-folder . make new NAME=my-part [CAD=build123d]
devcontainer exec --workspace-folder . make scad FILE=models/my-part/design.scad
devcontainer exec --workspace-folder . make cad FILE=models/my-part/design.py
devcontainer exec --workspace-folder . make verify STL=models/my-part/build/design.stl
devcontainer exec --workspace-folder . make render INPUT=models/my-part/design.scad
devcontainer exec --workspace-folder . make test
```
Inside the container, drop the `devcontainer exec ...` prefix. There is no `requirements.txt`/`pyproject`; Python CAD deps live in `/opt/cad-venv` and are installed by the devcontainer.

Sandbox ops (host): `grep '"decision":"DENY"' ~/agent-stack/logs/egress.jsonl | tail` shows what the proxy just blocked. To allow a host, re-boot with `AGENT_ALLOW_HOSTS="github.com,...,new.host" HOST_UID="$(id -u)" HOST_GID="$(id -g)" devcontainer up --workspace-folder .`, or extend the `ALLOW_HOSTS` default in `.devcontainer/docker-compose.yml` and re-`up` (match is exact-or-subdomain, case-insensitive). Full agent runbook: `.devcontainer/README.md`.

Run one test:
```bash
/opt/cad-venv/bin/python -m unittest tests.test_workflow_roundtrip.TestWorkflowCore.test_printer_profile_loading -v
/opt/cad-venv/bin/python -m unittest tests.test_workflow_roundtrip.TestContainerRoundTrip.test_openscad_full_round_trip -v
```
`TestWorkflowCore` runs on host stdlib; `TestContainerRoundTrip` skips unless `openscad`, `trimesh`, `build123d`, `PIL`, and `matplotlib` are available. A host-only green `make test` is not full verification.

## Command/output gotchas
- `make scad` writes `build/<scad-basename>.stl`, so `FILE=models/foo/design.scad` produces `models/foo/build/design.stl`, **not** `build/foo.stl`. It also exports `.3mf`.
- The Build123d scaffold exports `build/<slug>.stl` and `build/<slug>.step`.
- `make scad` cannot pass OpenSCAD `-D` overrides. For variants run OpenSCAD directly, then validate/render, e.g. `openscad --export-format binstl -o build/design_small.stl -D vent_length=130 design.scad`.
- `make render INPUT=.../design.scad` is the safe form; it writes to the sibling `renders/`. For an STL the script defaults to `<stl-parent>/renders` (i.e. `build/renders/`), so call `scripts/render_views.py ... --out-dir models/<slug>/renders` directly if needed.
- `make cad` validates/renders every `build/*.stl`, including stale outputs left in that folder.
- `printable: true` from `stl_validate.py` only means no hard errors. Disconnected components, >45° overhang, ungrounded Z, and sub-1.2 mm extents are **warnings**; inspect them. Use `--allow-multi-part` only for intentional multi-part prints.
- `render_views.py` auto-compares against the first alphabetical image in `photos/`; with multiple variants pass `--compare photos/<file>` explicitly.
- Generated `build/` and `renders/` files are tracked for ready models; do not gitignore or delete them.
- Variants/Customizer (per "Running Customizer at Home", FollyMaker 2021): annotate tunable vars in `design.scad` with `/* [Section] */` headers and `// [min:step:max]` ranges so the OpenSCAD GUI Customizer pane shows them cleanly; CLI `-D` overrides remain the canonical container path. GUI Customizer *parameter sets* are saved as companion `.json` files (not inside the `.scad`) — when moving/copying a model, move any `*.json` presets with it, and grep incoming `.scad` for `use<>`/`include<>`/absolute `import()` paths before trusting it (dead-path stubs happen: flugloch-regler, mini-nuc-excluder).

## Printer / design baseline
- Build volume `220 x 220 x 250 mm` (`50 mm` Z safety margin → **`200 mm` usable max Z**), `0.4 mm` nozzle. Profile: `.devcontainer/config/printer-ender3v2.env`.
- Minimum wall `1.2 mm` (3 perimeters; use `1.6 mm` for load-bearing/outdoor parts). Clearances: `+0.30 mm` slip, `+0.15 mm` press, `+0.20 mm` thread/rail. PETG preferred for outdoor/hive parts.
- Put the largest flat face at `Z = 0.0 mm`; keep unsupported overhangs `<= 45°`; use teardrops/chamfers for horizontal holes.
- OpenSCAD: `$fn = 64` (`96` for precision curves) and `eps = 0.05` overshoot on every boolean cut to avoid coplanar faces/Z-fighting.

## Layout / references
- `scripts/`: `scaffold_model.py`, `scad_build.sh`, `stl_validate.py`, `render_views.py`; the `Makefile` is the normal entrypoint.
- `tests/fixtures/example-bracket/` is the reference 60 x 25 x 20 mm bracket (SCAD + Build123d + photo). Keep it working when changing the workflow.
- Full intake/design/visual-critique workflow: `.agents/skills/cad-to-stl/SKILL.md`; FDM fit/wall rules: `.agents/skills/cad-to-stl/references/fdm-design-rules.md`. `.kiro/steering/3d-stl-workflow.md` mirrors the non-negotiables.
- `old_ref_models/` is legacy reference material; `.ref*` paths are local scratch and gitignored.
