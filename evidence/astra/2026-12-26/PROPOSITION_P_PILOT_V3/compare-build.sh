set -eu
mkdir -p build
"${CXX:-c++}" -std=c++17 -O3 -fno-fast-math ${CPPFLAGS:-} -Isrc regression.cpp -o build/field ${LDFLAGS:-} -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
