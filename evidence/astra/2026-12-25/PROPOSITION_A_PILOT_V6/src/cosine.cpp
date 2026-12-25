// Certified dyadic cells at precision 128, higher internal precision only
// to identify a unique cell. Nodes themselves use the v5 interval type.
#include <gmpxx.h>
#include <iostream>
#include <mpfr.h>
int main() {
  mpfr_t lo, hi, a, b;
  mpfr_inits2(256, lo, hi, a, b, (mpfr_ptr)0);
  for (int n : {9, 10, 11, 12, 13, 14, 16, 24, 26, 30, 36}) {
    for (int k = 1; k < n; k++) {
      if (3 * k == 2 * n) {
        std::cout << n << " " << k << " " << (mpz_class(1) << 127) << "\n";
        continue;
      }
      mpq_class arg(k, 2 * n);
      arg.canonicalize();
      mpfr_set_q(lo, arg.get_mpq_t(), MPFR_RNDD);
      mpfr_set_q(hi, arg.get_mpq_t(), MPFR_RNDU);
      mpfr_cospi(a, hi, MPFR_RNDD);
      mpfr_cospi(b, lo, MPFR_RNDU);
      mpfr_mul_2ui(a, a, 128, MPFR_RNDD);
      mpfr_mul_2ui(b, b, 128, MPFR_RNDU);
      mpz_class l, h;
      mpfr_get_z(l.get_mpz_t(), a, MPFR_RNDD);
      mpfr_get_z(h.get_mpz_t(), b, MPFR_RNDD);
      if (l != h)
        return 1;
      std::cout << n << " " << k << " " << l << "\n";
    }
  }
  mpfr_clears(lo, hi, a, b, (mpfr_ptr)0);
}
