#!/usr/bin/env bash
set -euo pipefail

# Helper script to check STL printability inside or outside the devcontainer
if [ "$#" -lt 1 ]; then
    echo "Usage: $0 <path-to-stl> [extra stl_validate.py args]"
    exit 1
fi

python3 "$(git rev-parse --show-toplevel 2>/dev/null || pwd)/scripts/stl_validate.py" "$@"
