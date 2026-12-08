#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
cxx="$(command -v "${CXX:-c++}")"
"$cxx" -std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math ${CPPFLAGS:-} src/axis.cpp -o build/axis ${LDFLAGS:-} -lmpfr -lgmpxx -lgmp
"$cxx" --version > build/compiler.txt
printf '%s\n' "CXX=$cxx" "CPPFLAGS=${CPPFLAGS:-}" "LDFLAGS=${LDFLAGS:-}" 'CXXFLAGS=-std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math' > build/flags.txt
ldd build/axis > build/libraries.txt
sha256sum build/axis > build/axis.sha256
