ARG VARIANT="jammy"
FROM mcr.microsoft.com/vscode/devcontainers/base:0-${VARIANT}

# Set CAD/Python build arguments
ARG PYTHON_VERSION="3.11"
ARG INSTALL_SLICER="false"
ARG INSTALL_BLENDER="false"

# Copy library scripts
COPY library-scripts/*.sh /tmp/library-scripts/
RUN chmod +x /tmp/library-scripts/*.sh

# Install common utilities and dependencies (aligned with aws-terraform-dev-container)
USER root
RUN /tmp/library-scripts/common-utils.sh

# Install OpenSCAD, headless OpenGL/Xvfb, mesh validation, and Python CAD stack (build123d, trimesh, manifold3d)
RUN /tmp/library-scripts/cad-tools.sh \
    "${PYTHON_VERSION}" \
    "${INSTALL_SLICER}" \
    "${INSTALL_BLENDER}"

# Copy scripts and configuration. Lives under /opt (not $HOME) because the
# sandboxed agent mounts a tmpfs over /home/vscode, which would hide them.
COPY scripts /opt/cad-devcontainer/scripts
COPY config /opt/cad-devcontainer/config
RUN chmod +x /opt/cad-devcontainer/scripts/*.sh 2>/dev/null || true \
    && chown -R vscode:vscode /opt/cad-devcontainer

# Set up SSH and cache directories
RUN mkdir -p /home/vscode/.ssh /home/vscode/.cache/uv \
    && chown -R vscode:vscode /home/vscode/.ssh /home/vscode/.cache \
    && chmod 700 /home/vscode/.ssh

# Clean up
RUN apt-get clean -y \
    && rm -rf /var/lib/apt/lists/* \
    && rm -rf /tmp/library-scripts

# Copy post-start script
COPY post-start.sh /usr/local/bin/post-start
RUN chmod +x /usr/local/bin/post-start

# Put CAD virtualenv on PATH and configure headless OpenGL for offscreen rendering
ENV PATH="/opt/cad-venv/bin:${PATH}"
ENV PYOPENGL_PLATFORM="osmesa"
ENV PRINTER_PROFILE="/opt/cad-devcontainer/config/printer-ender3v2.env"

# Switch back to vscode user
USER vscode
