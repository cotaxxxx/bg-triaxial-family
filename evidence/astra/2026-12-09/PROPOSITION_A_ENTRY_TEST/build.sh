#!/bin/sh
set -eu
exec ${CXX:-c++} ${CPPFLAGS:-} -std=c++17 -O2 -Wall -Wextra -Werror -fno-fast-math entry.cpp ${LDFLAGS:-} -lmpfr -lgmpxx -lgmp -o entry
