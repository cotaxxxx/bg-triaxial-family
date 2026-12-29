#!/bin/bash
# Tag every commit cited in six published papers, so that the links survive the removal of working branches.
# It only adds tags. It changes no branch and no file.  Run inside a clone of bg-triaxial-family.
set -e
git fetch -q origin
L=$(git show origin/evidence/triaxial-chat:evidence/chat/2026-12-30/TAGS/cited_commits.txt)
echo "$L" | while read name c; do git rev-parse -q --verify "refs/tags/$name" >/dev/null || git tag "$name" "$c"; done
git push origin $(echo "$L" | sed 's#^\([^ ]*\) .*#refs/tags/\1#')
echo "expected $(echo "$L" | wc -l), on GitHub: $(git ls-remote --tags origin | grep -cE 'refs/tags/(paper4|sphere|ruler|two-more|way-back|outside-in)/')"
