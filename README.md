# 3dmodels

The more recent models used https://www.tinkercad.com/ and https://simplyprint.io/  to manage the printer and slicing from a chromebook.

Models were designed/tailored and then printed on Ender3 v2.

## Containerized Parametric CAD & STL Workflow

This repository includes a VS Code Dev Container (`.devcontainer/`) and agent workflow (`AGENTS.md`, `.agents/skills/cad-to-stl/SKILL.md`, `.kiro/steering/3d-stl-workflow.md`) for turning reference photos and measured dimensions into validated, print-ready `.stl` / `.3mf` / `.step` files.

### Shared Devcontainer Base
- Shares the `mcr.microsoft.com/vscode/devcontainers/base:0-ubuntu-22.04` base image (`VARIANT="ubuntu-22.04"`) with `aws-terraform-dev-container`.
- Pre-installs OpenSCAD, `xvfb` + Mesa headless OpenGL, `admesh`, `uv`, `build123d`, `trimesh`, `manifold3d`, `matplotlib`, and `Pillow`.
- Targets the **Creality Ender 3 v2** profile (`.devcontainer/config/printer-ender3v2.env`: `220 x 220 x 250 mm` hardware, `50 mm` Z safety margin → `200 mm` usable max Z, `0.4 mm` nozzle).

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

### Troubleshooting
If `.scad` models don't load/preview when selected in VS Code:
1. Make sure VS Code is running inside the devcontainer (**Dev Containers: Reopen in Container**).
2. Run `xhost +local:` in a host console to allow local X11 connections from the container.

## Models

Managed models live in `models/<slug>/` with specs, parametric source, README, and validated outputs. Legacy root files stay put until migrated.

See [models/README.md](./models/README.md) for the full model table with descriptions and status.
