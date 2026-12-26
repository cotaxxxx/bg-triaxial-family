#!/bin/sh
# Development build only. No download, no install, no research-PC action.
set -eu
cd "$(dirname "$0")"
: "${CXX:=g++}"
if ! command -v pkg-config >/dev/null || ! pkg-config --exists flint; then
    echo "STOP: FLINT development headers/library and flint.pc required." >&2
    exit 2
fi
pkg-config --modversion flint
"$CXX" --version | head -1
# Deliberately no -ffast-math, no native architecture dependence.
# shellcheck disable=SC2046
"$CXX" -O3 -std=c++17 -fPIC -shared -fno-fast-math -Wall -Wextra \
    $(pkg-config --cflags flint) fast_point.cpp -o libpfast.so.tmp \
    $(pkg-config --libs flint) -Wl,-z,defs
mv libpfast.so.tmp libpfast.so
