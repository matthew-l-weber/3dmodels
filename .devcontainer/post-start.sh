#!/usr/bin/env bash
set -e

if [ -f "/home/vscode/.devcontainer/config/printer-ender3v2.env" ]; then
    set -a
    # shellcheck disable=SC1091
    source "/home/vscode/.devcontainer/config/printer-ender3v2.env"
    set +a
fi

chmod +x /home/vscode/.devcontainer/scripts/*.sh 2>/dev/null || true

printf "\e[0;32m3D STL & Parametric CAD Environment: %s\e[0m\n\n" "$(basename "$PWD")"

echo "=== Installed CAD & Mesh Tools ==="
echo "OpenSCAD: $(openscad --version 2>&1 | head -n 1 || echo 'not found')"
echo "ADMesh: $(admesh --version 2>&1 | head -n 1 || echo 'not found')"
echo "Python (CAD): $(/opt/cad-venv/bin/python --version 2>&1 || python3 --version)"
/opt/cad-venv/bin/python -c "
for pkg in ('build123d', 'trimesh', 'manifold3d', 'matplotlib', 'PIL'):
    try:
        m = __import__(pkg)
        print(f'  {pkg}: {getattr(m, \"__version__\", \"installed\")}')
    except Exception as exc:
        print(f'  {pkg}: missing ({exc})')
" 2>/dev/null || true
echo "uv: $(uv --version 2>&1 || echo 'not found')"
echo "Pre-commit: $(pre-commit --version 2>&1 || echo 'not found')"
echo ""

echo "=== Target Printer Profile ==="
echo "Printer: ${PRINTER_NAME:-Creality Ender 3 v2}"
echo "Build Volume: ${BUILD_VOLUME_X:-220} x ${BUILD_VOLUME_Y:-220} x ${BUILD_VOLUME_Z:-250} mm (Z safety margin: ${Z_SAFETY_MARGIN_MM:-50} mm -> usable max Z: $(( ${BUILD_VOLUME_Z:-250} - ${Z_SAFETY_MARGIN_MM:-50} )) mm)"
echo "Nozzle: ${NOZZLE_DIAMETER:-0.4} mm (min wall >= ${MIN_WALL_MM:-1.2} mm)"
echo ""

echo "=== Helpful Commands ==="
echo "make scad FILE=path/to/model.scad        - Compile .scad -> .stl, validate, and render views"
echo "make cad FILE=path/to/model.py           - Run Build123d script, validate, and render views"
echo "make verify STL=path/to/model.stl        - Run watertight/manifold/Ender3-v2 checks"
echo "make render STL=path/to/model.stl        - Render 4-angle contact sheet PNG"
echo ""
