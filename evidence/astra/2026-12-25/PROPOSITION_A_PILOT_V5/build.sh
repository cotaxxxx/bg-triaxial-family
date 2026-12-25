#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
cxx="$(command -v "${CXX:-c++}")"
for name in axis entry centre update reuse; do
 "$cxx" -std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math ${CPPFLAGS:-} "src/$name.cpp" -o "build/$name" ${LDFLAGS:-} -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
done
"$cxx" --version > build/compiler.txt
printf '%s\n' "CXX=$cxx" "CPPFLAGS=${CPPFLAGS:-}" "LDFLAGS=${LDFLAGS:-}" "MPFR_LINK=${MPFR_LINK:--lmpfr}" 'CXXFLAGS=-std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math' > build/flags.txt
ldd build/entry > build/libraries.txt
ldd build/axis >> build/libraries.txt
ldd build/centre >> build/libraries.txt
ldd build/update >> build/libraries.txt
ldd build/reuse >> build/libraries.txt
sha256sum build/entry build/axis build/centre build/update build/reuse > build/binaries.sha256
build/entry --version > build/version.txt
build/axis --version >> build/version.txt
