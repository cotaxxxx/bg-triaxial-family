#!/bin/sh
# All checks.  Run from the repository root:  sh viewer3d/checks/run_checks.sh   (needs python3 with numpy, node with Playwright + Chromium)
set -e
C=viewer3d/checks; H=viewer3d/ellipsoid_viewer.html; T=$(mktemp -d)
git show 197bd7d34b270e788cf435500c47fe96e0112f7d:evidence/astra/2026-12-09/PROPOSITION_A_BUNDLE_V2/inputs/map.jsonl.gz > "$T/map.gz"
for f in strips_exact uncertified_axis_points; do git show b79b8e4b2efecd1327baa2d674e970f889d385a8:viewer/data/$f.json > "$T/$f.json"; done
sh viewer3d/make_viewer.sh > "$T/a"; sh viewer3d/make_viewer.sh > "$T/b"; cmp "$T/a" "$T/b"; echo "two builds identical"; cat "$T/a"
python3 -I $C/make_cases.py "$T/strips_exact.json" "$T/cases.json"
(node $C/positions.js $H "$T/uncertified_axis_points.json" "$T/pos.json"; python3 $C/positions.py "$T/pos.json" "$T/uncertified_axis_points.json" $C/positions_check.json > /dev/null) &
node $C/browser_check.js $H "$T/cases.json" $C "$T" > /dev/null
python3 -I -B $C/compare.py "$T/cases.json" "$T/page_answers.json" "$T/map.gz" "$T/strips_exact.json" - $C/answers_check.json
wait; rm -rf "$T"
