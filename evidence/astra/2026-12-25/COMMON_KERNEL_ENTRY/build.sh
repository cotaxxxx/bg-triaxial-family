#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
cxx="$(command -v "${CXX:-c++}")"
"$cxx" -std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math ${CPPFLAGS:-} src/entry.cpp -o build/entry ${LDFLAGS:-} -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
"$cxx" --version > build/compiler.txt
printf '%s\n' "CXX=$cxx" "CPPFLAGS=${CPPFLAGS:-}" "LDFLAGS=${LDFLAGS:-}" "MPFR_LINK=${MPFR_LINK:--lmpfr}" 'CXXFLAGS=-std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math' > build/flags.txt
ldd build/entry > build/libraries.txt
sha256sum build/entry > build/entry.sha256
build/entry --version > build/version.txt
