#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
${CXX:-c++} -std=c++17 -O2 -fno-fast-math ${CPPFLAGS:-} tests/synthetic.cpp -o build/synthetic ${LDFLAGS:-} -lmpfr -lgmpxx -lgmp
build/synthetic
python3 -B tests/synthetic.py
