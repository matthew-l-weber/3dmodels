#!/usr/bin/env bash
# Host-side one-time setup for the sandboxed devcontainer.
#
# Run from the repo root ON THE HOST (never inside the container):
#   bash .devcontainer/host-init.sh
#
# Creates ~/agent-stack (proxy + secrets + audit log, OUTSIDE the repo so the
# agent cannot alter its own allowlist or tamper with the log) and pre-creates
# every agent state dir bind-mounted into the container, so docker never
# creates one as root. Existing host files are never overwritten.
set -euo pipefail

REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
STACK="$HOME/agent-stack"
TEMPLATE="$REPO_ROOT/.devcontainer/egress-proxy/proxy.py"

mkdir -p "$STACK/logs"
chmod 700 "$STACK"

if [ ! -f "$STACK/proxy.py" ]; then
    cp "$TEMPLATE" "$STACK/proxy.py"
    chmod 600 "$STACK/proxy.py"
    echo "installed $STACK/proxy.py"
elif ! cmp -s "$TEMPLATE" "$STACK/proxy.py"; then
    echo "note: $STACK/proxy.py differs from the repo template; host copy kept."
    echo "      review with: diff $TEMPLATE $STACK/proxy.py"
fi
python3 -m py_compile "$STACK/proxy.py"
rm -rf "$STACK/__pycache__"

# Host-only credentials for proxy header injection (format: host|Header-Name|value).
# This file is mounted into the egress-proxy only -- never into the agent container.
if [ ! -f "$STACK/secrets.env" ]; then
    : > "$STACK/secrets.env"
    chmod 600 "$STACK/secrets.env"
    echo "created empty $STACK/secrets.env (mode 600)"
fi

for d in \
    "$HOME/.local/bin" \
    "$HOME/.config/opencode" "$HOME/.local/share/opencode" \
    "$HOME/.config/muse" "$HOME/.local/share/muse" \
    "$HOME/.config/antigravity" "$HOME/.local/share/antigravity" \
    "$HOME/.gemini"; do
    [ -e "$d" ] || mkdir -p "$d"
done

# opencode is file-mounted from its host install (compose volumes). If the
# source file is missing, docker silently creates a directory at its path,
# which then breaks installing opencode -- flag it here instead.
if [ -d "$HOME/.opencode/bin/opencode" ]; then
    echo "warning: $HOME/.opencode/bin/opencode is a directory (created by a previous 'up' without opencode installed); delete it, install opencode (https://opencode.ai), then re-run init."
elif [ ! -f "$HOME/.opencode/bin/opencode" ]; then
    echo "warning: $HOME/.opencode/bin/opencode not found; install opencode (https://opencode.ai) before 'up', or docker will bind-mount a directory in its place."
fi

cat <<EOF
agent-stack ready. Next:
  HOST_UID="\$(id -u)" HOST_GID="\$(id -g)" devcontainer up --workspace-folder .
  devcontainer exec --workspace-folder . opencode   # or: muse, agy
  tail -f ~/agent-stack/logs/egress.jsonl
EOF
