#!/bin/sh
# Rebuild the viewer from the two fixed inputs.  Run from the repository root:  sh viewer3d/make_viewer.sh
# Needs git (with the two commits below available) and python3 (standard library only).
set -e
T=$(mktemp -d)
git show 197bd7d34b270e788cf435500c47fe96e0112f7d:evidence/astra/2026-12-09/PROPOSITION_A_BUNDLE_V2/inputs/map.jsonl.gz > "$T/map.jsonl.gz"
git show b79b8e4b2efecd1327baa2d674e970f889d385a8:viewer/data/strips_exact.json > "$T/strips_exact.json"
python3 -I viewer3d/build_viewer.py "$T/map.jsonl.gz" "$T/strips_exact.json" viewer3d/template.html viewer3d/ellipsoid_viewer.html viewer3d/data/build_checks.json > /dev/null
sha256sum viewer3d/ellipsoid_viewer.html; rm -rf "$T"
