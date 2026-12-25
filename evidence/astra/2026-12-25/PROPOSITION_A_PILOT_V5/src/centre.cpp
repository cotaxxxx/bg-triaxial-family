#include "v2/quadrature.hpp"
using namespace std;
I Fh[257][7];
Fvalues f;
void init() {
  for (int i = 0; i <= 256; i++) {
    I z = dyadic(i, 8);
    f.at_z(z, 4);
    for (int n = 5; n <= 6; n++)
      Fh[i][n] = f.table.at(i)[n];
  }
}
struct V {
  I s, t, bb, cc, ib, ic;
  V(int axis, I S, I T) : s(S), t(T) {
    bb = axis == 1 ? sq(s) : sq(t);
    cc = axis == 1 ? sq(s * t) : 1 / sq(s);
    ib = 1 / bb;
    ic = 1 / cc;
  }
};
struct D {
  I g[7], F[7], l, M, h[7], c, v, k, bt, ct, nb, nc, den, norm;
  D(const V &A, I C, I X, I Y, I R, int n) : c(C) {
    bt = A.bb * X;
    ct = A.cc * Y;
    nb = A.ib * X;
    nc = A.ic * Y;
    den = sq(c - R) + bt + ct;
    norm = sq(c) + nb + nc;
    l = 1 / den;
    M = 1 / sqrtI(den * norm);
    v = (R - c) * l;
    k = 1 - c * R;
    h[0] = 1;
    h[1] = -v;
    g[0] = meet(k * M, I(Q(0), Q(1)));
    for (int j = 1; j <= n; j++) {
      if (j > 1)
        h[j] = -(2 * j - 1) * v * h[j - 1] - (j - 1) * (j - 1) * l * h[j - 2];
      g[j] = M * (k * h[j] - j * c * h[j - 1]);
    }
    auto a = f.at(g[0], 4);
    for (int i = 0; i <= 4; i++)
      F[i] = i % 2 ? -a[i] : a[i];
    if (n >= 5) {
      I z = (1 - g[0]) * 256;
      int i = mpfr_get_si(z.l.x, down), j = mpfr_get_si(z.h.x, up);
      F[5] = -I(Fh[i][5].l, Fh[j][5].h);
      F[6] = I(Fh[i][6].l, Fh[j][6].h);
    }
  }
  I comp(int n, const I *A) {
    I x = g[1], y = g[2], z = g[3], u = g[4], a = sq(x), b = sq(y);
    if (n == 3)
      return A[1] * z + 3 * A[2] * x * y + A[3] * a * x;
    if (n == 4)
      return A[1] * u + A[2] * (4 * x * z + 3 * b) + 6 * A[3] * a * y +
             A[4] * sq(a);
    if (n == 5)
      return A[1] * g[5] + A[2] * (5 * x * u + 10 * y * z) +
             A[3] * (10 * a * z + 15 * x * b) + 10 * A[4] * a * x * y +
             A[5] * sq(a) * x;
    return A[1] * g[6] + A[2] * (6 * x * g[5] + 15 * y * u + 10 * sq(z)) +
           A[3] * (15 * a * u + 60 * x * y * z + 15 * y * b) +
           A[4] * (20 * a * x * z + 45 * a * b) + 15 * A[5] * sq(a) * y +
           A[6] * a * sq(a);
  }
  I J(int n) { return k * comp(n, F) - n * c * comp(n - 1, F); }
  // derivative w.r.t. log(l(0)), holding M(0) fixed
  I L() {
    I p[5], b[5];
    p[0] = 0;
    p[1] = -v;
    for (int j = 2; j <= 4; j++)
      p[j] =
          h[j] - (2 * j - 1) * v * p[j - 1] - (j - 1) * (j - 1) * l * p[j - 2];
    for (int j = 1; j <= 4; j++)
      b[j] = M * (p[j] - j * c * p[j - 1]);
    I a0 = F[1], a1 = F[2] * g[1], a2 = F[3] * sq(g[1]) + F[2] * g[2],
      a3 = comp(3, F + 1);
    return a0 * b[4] + 4 * a1 * b[3] + 6 * a2 * b[2] + 4 * a3 * b[1] -
           4 * c * (a0 * b[3] + 3 * a1 * b[2] + 3 * a2 * b[1]);
  }
};
// Fixed real Gauss sum only. W belongs to the original fourth derivative.
int main(int argc, char **argv) try {
  if (argc != 9 && argc != 10)
    return 2;
  init();
  int i = stoi(argv[1]), q = stoi(argv[2]), n = stoi(argv[7]);
  Q x(argv[3]), y(argv[4]), u(argv[5]), w(argv[6]), b(argv[8]);
  if ((i != 1 && i != 2) || (q != 10 && q != 14) || (n != 1 && n != 8) ||
      b != Q(1, 16) || x < 1 || x > y || y > Q(16, 5) || u < 1 || u > w ||
      w > 6)
    return 2;
  bool trace = argc == 10 && string(argv[9]) == "trace";
  I s(x, y), t(u, w);
  V A(i, s, t), C(i, I(Q((x + y) / 2)), I(Q((u + w) / 2)));
  Evaluation e(Shape(i, s, t, 0, b, 0), Quantity::E4, q, f);
  auto original = e.integrate(q);
  if (e.stats.fallback) {
    cout << "{\"fallback\":" << e.stats.fallback << "}\n";
    return 5;
  }
  auto ub = e.uniform_bound();
  I sums[4], six[8], ranges[8];
  for (int k = 0; k < n; k++)
    ranges[k] = I(Q(b * k / n), Q(b * (k + 1) / n));
  vector<Panel> pending(1);
  int count = 0;
  while (!pending.empty()) {
    auto p = pending.back();
    pending.pop_back();
    bool fx = !positive(e.direction(p, 0, ub)),
         fy = !positive(e.direction(p, 1, ub));
    if (fx || fy) {
      int dir = fx && fy ? (p.theta.d <= p.phi.d ? 0 : 1) : (fx ? 0 : 1);
      Range part = dir == 0 ? p.theta : p.phi;
      if (part.d >= 12)
        throw runtime_error("fallback");
      for (int j : {1, 0}) {
        Panel z = p;
        (dir == 0 ? z.theta : z.phi) = part.child(j);
        pending.push_back(z);
      }
      continue;
    }
    I area = dyadic(1, p.theta.d + p.phi.d);
    for (auto &a : e.rule.nodes) {
      auto P = e.polar(p.theta.mid() + p.theta.half() * a.z);
      for (auto &d : e.rule.nodes) {
        count++;
        I phi = (p.phi.mid() + p.phi.half() * d.z) / 2;
        I X = sq(P.s) * sq(trig(phi, true)), Y = sq(P.s) * sq(trig(phi, false));
        I W = area * a.weight * d.weight * PI * P.s / 2;
        if (trace) {
          for (auto z : {P.c, X, Y, W})
            cerr << setprecision(20) << mpfr_get_ld(z.l.x, MPFR_RNDN) << " ";
          cerr << "\n";
        }
        D h(A, P.c, X, Y, I(0), 5), m(C, P.c, X, Y, I(0), 4);
        I G[5];
        for (int j = 0; j <= 4; j++)
          G[j] = h.g[0] * h.F[j + 1] + j * h.F[j];
        I dm = h.comp(4, G) - 4 * h.c * h.comp(3, G), dl = h.L();
        auto diff = [&](I v, I n) {
          I a = v / h.den;
          return (n / h.norm - a) * dm - 2 * a * dl;
        };
        I ds =
            i == 1 ? diff(h.bt + h.ct, h.nb + h.nc) / s : -diff(h.ct, h.nc) / s;
        I dt = i == 1 ? diff(h.ct, h.nc) / t : diff(h.bt, h.nb) / t;
        I vals[] = {m.J(4), ds, dt, h.J(5)};
        for (int j = 0; j < 4; j++)
          sums[j] = sums[j] + W * vals[j];
        for (int k = 0; k < n; k++) {
          D r(A, P.c, X, Y, ranges[k], 6);
          six[k] = six[k] + W * r.J(6);
        }
      }
    }
  }
  if (count != e.stats.nodes)
    throw runtime_error("nodes");
  cout << "{\"complete\":true,\"axis\":" << i << ",\"q\":" << q << ",\"P\":[\""
       << x << "\",\"" << y << "\",\"" << u << "\",\"" << w << "\"],\"R\":\""
       << b << "\",\"nodes\":" << count << ",\"panels\":" << e.stats.panels
       << ",\"fallback\":0,\"old\":" << original
       << ",\"W\":" << e.stats.angular_width << ",\"S0\":" << sums[0]
       << ",\"Ds\":" << sums[1] << ",\"Dt\":" << sums[2]
       << ",\"R5\":" << sums[3] << ",\"R6\":[";
  for (int k = 0; k < n; k++)
    cout << (k ? "," : "") << six[k];
  cout << "]}\n";
  return 0;
} catch (const domain_error &e) {
  cerr << e.what();
  return 3;
} catch (const exception &e) {
  cerr << e.what();
  return 2;
}
