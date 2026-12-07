#!/usr/bin/env bash
set -euo pipefail

# Compile an OpenSCAD (.scad) file to binary STL (and optional 3MF) with strict error checking.
usage() {
    echo "Usage: $0 <input.scad> [output.stl] [--3mf]"
    exit 1
}

if [ "$#" -lt 1 ]; then
    usage
fi

INPUT_SCAD="$1"
shift

if [ ! -f "$INPUT_SCAD" ]; then
    echo "ERROR: Input file not found: $INPUT_SCAD" >&2
    exit 1
fi

OUTPUT_STL=""
EXPORT_3MF="false"

while [ "$#" -gt 0 ]; do
    case "$1" in
        --3mf)
            EXPORT_3MF="true"
            ;;
        -h|--help)
            usage
            ;;
        *)
            if [ -z "$OUTPUT_STL" ]; then
                OUTPUT_STL="$1"
            else
                echo "ERROR: Unexpected argument: $1" >&2
                usage
            fi
            ;;
    esac
    shift
done

if [ -z "$OUTPUT_STL" ]; then
    OUTPUT_STL="${INPUT_SCAD%.scad}.stl"
fi

mkdir -p "$(dirname "$OUTPUT_STL")"
LOG_FILE="$(mktemp)"
trap 'rm -f "$LOG_FILE"' EXIT

echo "Compiling $INPUT_SCAD -> $OUTPUT_STL ..."
if ! openscad --export-format binstl -o "$OUTPUT_STL" "$INPUT_SCAD" 2>&1 | tee "$LOG_FILE"; then
    echo "ERROR: OpenSCAD failed for $INPUT_SCAD" >&2
    exit 1
fi

if grep -qE "^ERROR:" "$LOG_FILE"; then
    echo "ERROR: OpenSCAD reported errors during compilation." >&2
    exit 1
fi

if [ ! -s "$OUTPUT_STL" ]; then
    echo "ERROR: Generated STL is empty: $OUTPUT_STL" >&2
    exit 1
fi

if [ "$EXPORT_3MF" = "true" ]; then
    OUTPUT_3MF="${OUTPUT_STL%.stl}.3mf"
    echo "Exporting $INPUT_SCAD -> $OUTPUT_3MF ..."
    openscad --export-format 3mf -o "$OUTPUT_3MF" "$INPUT_SCAD" 2>&1 | tee -a "$LOG_FILE"
fi

echo "Built: $OUTPUT_STL ($(stat -c%s "$OUTPUT_STL") bytes)"
