#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
python3 -B src/run_e4.py --check-inputs >/dev/null
python3 -B src/samples.py
if ! prereq_packages=$(dpkg-query -W -f='${binary:Package}\t${db:Status-Status}\t${Version}\n' libmpfr-dev libgmp-dev); then
  printf '%s\n' "$prereq_packages"
  printf '%s\n' 'STOP: MPFR/GMP development package check failed. Save this log and report.' >&2
  exit 1
fi
printf '%s\n' "$prereq_packages"
printf '%s\n' "$prereq_packages" | awk -F '\t' '
  $1 ~ /^lib(mpfr|gmp)-dev(:[^[:blank:]]+)?$/ && $2 == "installed" && $3 != "" { found++ }
  END { exit found != 2 }
'
printf '#include <gmp.h>\n#include <mpfr.h>\n#if GMP_LIMB_BITS != 64\n#error Expected 64-bit GMP limb\n#endif\n' |
  gcc -E -x c - >/dev/null
printf '%s\n' 'Preflight complete: no numerical test has been started.'
