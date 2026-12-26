set -eu
mkdir -p build
for dir in ../PROPOSITION_P_PILOT .; do
 name=field
 if [ "$dir" != . ];then name=old_field;fi
 c++ -O3 -std=c++17 -fno-fast-math -I"$dir/src" regression.cpp -o "build/$name" -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
done
c++ -O3 -std=c++17 -fno-fast-math ../PROPOSITION_P_PILOT/src/p.cpp -o build/old -lgmpxx -lgmp "${MPFR_LINK:--lmpfr}"
