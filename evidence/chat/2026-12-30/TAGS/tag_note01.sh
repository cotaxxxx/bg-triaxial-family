#!/bin/bash
# Tag the commits cited in Research Note 01. It only adds tags.  Run inside a clone of bg-triaxial-family.
set -e
git fetch -q origin
L=$(git show origin/evidence/triaxial-chat:evidence/chat/2026-12-30/TAGS/cited_commits_note01.txt)
echo "$L" | while read name c; do git rev-parse -q --verify "refs/tags/$name" >/dev/null || git tag "$name" "$c"; done
git push origin $(echo "$L" | sed 's#^\([^ ]*\) .*#refs/tags/\1#')
echo "expected $(echo "$L" | wc -l), on GitHub: $(git ls-remote --tags origin | grep -c 'refs/tags/note01/')"
