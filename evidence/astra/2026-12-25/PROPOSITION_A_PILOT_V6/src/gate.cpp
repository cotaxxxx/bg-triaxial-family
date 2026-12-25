#include "v2/angular.hpp"
#include <iostream>
#include <set>
// Bound the Lebesgue function on the prescribed 65536 midpoints.
// Exact T_m at a dyadic midpoint, followed by one fixed-point truncation.
// A term 2*T_m(x)*cospi(...) has error <=4/S+2/S^2.
using Zint = mpz_class;
using Wide = __int128;
constexpr long S = 1L << 48;
long bound(int n) {
  long c[36][36] = {};
  for (int j = 0; j < n; j++)
    for (int m = 1; m < n; m++) {
      I z = trig(I(Q((2 * j + 1) * m, 2 * n)), true) * S;
      c[j][m] = mpfr_get_si(z.l.x, down);
      if (exact(z.h) > Q(c[j][m] + 1)) {
        // The enclosing interval may straddle an exact integer.
        if (exact(z.h) > Q(c[j][m] + 2))
          throw std::runtime_error("cosine width");
        ++c[j][m];
      }
    }
  long peak = 0;
  for (long j = 0; j < 65536; j++) {
    long x = 2 * j + 1 - 65536;
    Zint a = 1, b = x;
    long v[36] = {};
    for (int m = 1; m < n; m++) {
      Zint shifted = (b << 48) >> (16 * m);
      v[m] = shifted.get_si();
      Zint next = (2 * x) * b - (a << 32);
      a = b;
      b = next;
    }
    Wide sum = 0;
    for (int h = 0; h < n; h++) {
      Wide p = Wide(S) * S;
      for (int m = 1; m < n; m++)
        p += 2 * Wide(v[m]) * c[h][m];
      sum += p < 0 ? -p : p;
    }
    // ceil(S * sum |ell|), plus 5 units per mode.
    long upper = long((sum + Wide(S) * n - 1) / (Wide(S) * n)) + 5 * (n - 1);
    peak = std::max(upper, peak);
  }
  if (Wide(2) * 65536 * peak > Wide(7) * S * (65536 - (n - 1) * (n - 1)))
    throw std::runtime_error("Lebesgue");
  return peak;
}
int main() {
  for (int n : {9, 10, 11, 12, 13, 14, 16, 24, 26, 30, 36})
    std::cout << n << " " << bound(n) << "\n";
}
