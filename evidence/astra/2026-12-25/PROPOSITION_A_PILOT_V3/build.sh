#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
cxx="$(command -v "${CXX:-c++}")"
for name in axis entry; do
 "$cxx" -std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math ${CPPFLAGS:-} "src/$name.cpp" -o "build/$name" ${LDFLAGS:-} -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
done
"$cxx" --version > build/compiler.txt
printf '%s\n' "CXX=$cxx" "CPPFLAGS=${CPPFLAGS:-}" "LDFLAGS=${LDFLAGS:-}" "MPFR_LINK=${MPFR_LINK:--lmpfr}" 'CXXFLAGS=-std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math' > build/flags.txt
ldd build/entry > build/libraries.txt
ldd build/axis >> build/libraries.txt
sha256sum build/entry build/axis > build/binaries.sha256
build/entry --version > build/version.txt
build/axis --version >> build/version.txt
