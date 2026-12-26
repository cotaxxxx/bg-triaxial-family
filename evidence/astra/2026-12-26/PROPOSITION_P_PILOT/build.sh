#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -Werror -fno-fast-math ${CPPFLAGS:-} src/p.cpp -o build/p ${LDFLAGS:-} -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
