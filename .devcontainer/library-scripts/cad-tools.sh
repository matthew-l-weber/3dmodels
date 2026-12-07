#!/usr/bin/env bash
set -e

PYTHON_VERSION="${1:-3.11}"
INSTALL_SLICER="${2:-false}"
INSTALL_BLENDER="${3:-false}"

export DEBIAN_FRONTEND=noninteractive

echo "Installing OpenSCAD, headless rendering dependencies, and mesh tools..."
apt-get update
apt-get -y install --no-install-recommends \
    openscad \
    admesh \
    xvfb \
    xauth \
    libgl1-mesa-glx \
    libgl1-mesa-dri \
    libglu1-mesa \
    libegl1 \
    libosmesa6 \
    libosmesa6-dev \
    libxrender1 \
    libxi6 \
    libxkbcommon0 \
    fonts-liberation

if [ "${INSTALL_SLICER}" = "true" ]; then
    echo "Installing PrusaSlicer CLI..."
    apt-get -y install --no-install-recommends prusa-slicer
fi

if [ "${INSTALL_BLENDER}" = "true" ]; then
    echo "Installing Blender for bpy mesh scripting..."
    apt-get -y install --no-install-recommends blender
fi

echo "Installing uv..."
curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="/usr/local/bin" sh

echo "Creating /opt/cad-venv with Python ${PYTHON_VERSION}..."
export UV_PYTHON_INSTALL_DIR="/opt/uv-python"
uv venv --python "${PYTHON_VERSION}" /opt/cad-venv

echo "Installing Python parametric CAD and mesh validation packages..."
uv pip install --python /opt/cad-venv/bin/python --no-cache \
    build123d \
    trimesh \
    manifold3d \
    numpy \
    scipy \
    shapely \
    networkx \
    rtree \
    lxml \
    matplotlib \
    pillow \
    pyrender \
    pyglet \
    pytest \
    ruff

chown -R vscode:vscode /opt/cad-venv /opt/uv-python
chmod -R a+rX /opt/uv-python

echo "CAD tooling installation complete!"
