#!/usr/bin/env bash
set -e

# Install common utilities and dependencies (aligned with aws-terraform-dev-container)
echo "Installing common utilities and dependencies..."
apt-get update
export DEBIAN_FRONTEND=noninteractive
apt-get -y install --no-install-recommends \
    apt-transport-https \
    ca-certificates \
    curl \
    git \
    gnupg \
    jq \
    lsb-release \
    make \
    python3 \
    python3-pip \
    software-properties-common \
    unzip \
    vim \
    wget \
    zip

# Install pre-commit
echo "Installing pre-commit..."
pip3 install --no-cache-dir pre-commit

# Create SSH directory
mkdir -p /home/vscode/.ssh
chown -R vscode:vscode /home/vscode/.ssh
chmod 700 /home/vscode/.ssh

echo "Common utilities installation complete!"
