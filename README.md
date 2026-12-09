# 3dmodels

The more recent models used https://www.tinkercad.com/ and https://simplyprint.io/  to manage the printer and slicing from a chromebook.

Models were designed/tailored and then printed on Ender3 v2.

## Containerized Parametric CAD & STL Workflow

This repository includes a VS Code Dev Container (`.devcontainer/`) and agent workflow (`AGENTS.md`, `.agents/skills/cad-to-stl/SKILL.md`, `.kiro/steering/3d-stl-workflow.md`) for turning reference photos and measured dimensions into validated, print-ready `.stl` / `.3mf` / `.step` files.

### Shared Devcontainer Base
- Shares the `mcr.microsoft.com/vscode/devcontainers/base:0-ubuntu-22.04` base image (`VARIANT="ubuntu-22.04"`) with `aws-terraform-dev-container`.
- Pre-installs OpenSCAD, `xvfb` + Mesa headless OpenGL, `admesh`, `uv`, `build123d`, `trimesh`, `manifold3d`, `matplotlib`, and `Pillow`.
- Targets the **Creality Ender 3 v2** profile (`.devcontainer/config/printer-ender3v2.env`: `220 x 220 x 250 mm`, `0.4 mm` nozzle).

### Quick Start
Run inside the devcontainer (or prefix with `devcontainer exec --workspace-folder . ` from the host after `devcontainer up --workspace-folder .`):
```bash
make help
make new NAME=my-part                   # defaults to OpenSCAD (or CAD=build123d)
make scad FILE=models/my-part/design.scad
make cad FILE=models/my-part/design.py
make verify STL=models/my-part/build/my-part.stl
make render INPUT=models/my-part/build/my-part.stl
make test                               # round-trip workflow unit/integration tests
```

## Models

Managed models live in `models/<slug>/` with specs, parametric source, README, and validated outputs. Legacy root files stay put until migrated.

| Model | Status | Note |
|---|---|---|
| [queen-mailing-cage](./models/queen-mailing-cage/README.md) | ready | Benton 3-hole replica |
| [queen-cage-1-0](./models/queen-cage-1-0/README.md) | ready | barred intro cage |
| [wire-shelf-hook](./models/wire-shelf-hook/README.md) | ready | flat-print hook |
| [vent](./models/vent/README.md) | ready | 180 + 130 sizes |
| [all-in-one-frame](./models/all-in-one-frame/README.md) | ready | needs owner check |
| Bee / Bee1 | candidate | unidentified pair |
| Bee_Entrance | candidate | entrance part |
| Flugloch-Regler | candidate | stub SCAD only |
| Mini-Push-Switch-6 | candidate | tiny, unknown mate |
| thermo-button | candidate | rev2 gcode exists |
| qc-1.0-text-spike | candidate | barred variant |
| queencellcage-v3 | candidate | spiked cell cage |
| DurchlaufKäfig-v2 | candidate | transit cage + lid |
| CE3-Bee-Entrance | broken | 0-byte 3MF |
| root SCAD pairs (6) | legacy + source | migrate later |
| zips / gcode / 3MF | reference | downloads, slices |
