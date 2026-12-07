#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash preflight.sh
mkdir synthetic_c_build
exec > >(tee synthetic_c_build/validation.log) 2>&1
gcc -O2 -std=gnu17 -Wall -Wextra -Wno-enum-conversion -fno-fast-math \
  -Werror=implicit-function-declaration -Werror=incompatible-pointer-types \
  -Werror=int-conversion -include mpfr.h tests/synthetic_jets.c \
  -o synthetic_c_build/synthetic_jets -lmpfr -lgmp
timeout --signal=TERM --kill-after=2s 15s synthetic_c_build/synthetic_jets
sha256sum synthetic_c_build/synthetic_jets tests/synthetic_jets.c
