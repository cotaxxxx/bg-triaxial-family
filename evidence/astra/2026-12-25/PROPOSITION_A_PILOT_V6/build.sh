#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
for f in gate point cosine; do
  "${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -Werror -fno-fast-math ${CPPFLAGS:-} "src/$f.cpp" -o "build/$f" ${LDFLAGS:-} -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
done
sha256sum build/gate build/point build/cosine >build/binaries.sha256
"${CXX:-c++}" --version >build/compiler.txt
ldd build/point >build/libraries.txt
