// One process per shape. Only use E4 on the enclosure of ONE real node.
#include "v2/quadrature.hpp"
using namespace std;
I coordinate(Q l, Q h, int n, int j) {
  if (j < 0 || j >= n)
    throw domain_error("index");
  // ascending roots
  I y = (2 * j + 1 == n) ? I(0) : -trig(I(Q(2 * j + 1, 2 * n)), true);
  return I(Q((l + h) / 2)) + I(Q((h - l) / 2)) * y;
}
int main() try {
  int axis, j, l, ns, nt, nr;
  if (!(cin >> axis >> j >> l >> ns >> nt >> nr) || axis < 1 || axis > 2 ||
      j < 0 || j > 3 || l < 0 || l > 7)
    return 2;
  Fvalues f;
  Q sl = 1 + Q(11 * j, 20), sh = 1 + Q(11 * (j + 1), 20), tl = 1 + Q(5 * l, 8),
    th = 1 + Q(5 * (l + 1), 8);
  sl.canonicalize();
  sh.canonicalize();
  tl.canonicalize();
  th.canonicalize();
  cout << setprecision(17);
  int a, b, c;
  double dc, dw;
  while (cin >> dc >> dw >> a >> b >> c) {
    cpu_deadline = cpu_time() + dc;
    wall_deadline = monotonic_time() + dw;
    double start = cpu_time();
    I s, t, r;
    if (a < 0) {
      // Registered development probes only.
      Q x, y, z;
      if (!(cin >> x >> y >> z))
        return 2;
      s = I(x);
      t = I(y);
      r = I(z);
    } else {
      s = coordinate(sl, sh, ns, a);
      t = coordinate(tl, th, nt, b);
      if (c < 0) {
        Q z;
        if (!(cin >> z))
          return 2;
        r = I(z);
      } else
        r = coordinate(Q(-1, 4), Q(1, 4), nr, c + nr / 2);
    }
    Q lo = exact(r.l), hi = exact(r.h);
    if (lo < 0 || hi > Q(1, 4) || exact(s.l) < sl || exact(s.h) > sh ||
        exact(t.l) < tl || exact(t.h) > th)
      throw domain_error("domain");
    Evaluation e(Shape(axis, s, t, lo, hi, 0), Quantity::E4, 16, f);
    I v = e.integrate(16);
    deadline();
    auto &m = e.stats;
    Q w = exact(v.h) - exact(v.l), ang = exact(m.angular_width.h),
      fb = exact(m.fallback_width.h);
    Q nw = exact(m.node_width.h);
    cout << "{\"index\":[" << a << "," << b << "," << c << "],\"s\":" << s
         << ",\"t\":" << t << ",\"radius\":" << e.a.r
         << ",\"q\":16,\"value\":" << v << ",\"panels\":" << m.panels
         << ",\"nodes\":" << m.nodes << ",\"fallback_panels\":" << m.fallback
         << ",\"half\":{\"angle\":\"" << Q(ang / 2) << "\",\"fallback\":\""
         << Q(fb / 2) << "\",\"node_round\":\"" << Q(nw / 2)
         << "\",\"assembly_round\":\"" << Q((w - ang - fb - nw) / 2)
         << "\"},\"delta\":\"" << Q(w / 2)
         << "\",\"cpu\":" << cpu_time() - start << ",\"complete\":true}"
         << endl;
  }
  return 0;
} catch (const BudgetExpired &) {
  return 4;
} catch (const exception &e) {
  cerr << e.what() << endl;
  return 2;
}
