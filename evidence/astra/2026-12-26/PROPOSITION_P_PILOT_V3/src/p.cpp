#include "real_rules.hpp"
#include <iostream>
#include <type_traits>
using namespace std;
struct Split {};
double cpu_limit;
void budget() {
  timespec t{};
  if (clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t))
    throw runtime_error("clock");
  if (t.tv_sec + t.tv_nsec * 1e-9 >= cpu_limit)
    std::exit(75);
}
I root(const I &x) { return I(1) / sqrtI(x); }
Z root(const Z &x) {
  if (!positive(x.re))
    throw Split{};
  return invroot(x);
}
I norm2(const I &x) { return sq(x); }
Z norm2(const Z &x) { return square(x); }
void lower(I &x, const I &b) { x = floor_at(x, b.l); }
void lower(Z &, const I &) {}
I bound(const I &x) { return absmax(x); }
I bound(const Z &x) { return mag(x); }
Fvalues vals;
template <class T, int N> struct Jet {
  T c[1 << N];
  Jet() = default;
  Jet(const T &v) { c[0] = v; }
  static Jet var(const I &v, int j) {
    Jet x{T(v)};
    if (j >= 0)
      x.c[1 << j] = T(I(1));
    return x;
  }
  friend Jet operator+(const Jet &a, const Jet &b) {
    Jet z;
    for (int i = 0; i < (1 << N); ++i)
      z.c[i] = a.c[i] + b.c[i];
    return z;
  }
  friend Jet operator-(const Jet &a, const Jet &b) {
    Jet z;
    for (int i = 0; i < (1 << N); ++i)
      z.c[i] = a.c[i] - b.c[i];
    return z;
  }
  friend Jet operator*(const Jet &a, const Jet &b) {
    Jet z;
    for (int i = 0; i < (1 << N); ++i) {
      z.c[i] = a.c[i] * b.c[0];
      for (int j = i; j; j = (j - 1) & i)
        z.c[i] = z.c[i] + a.c[i ^ j] * b.c[j];
    }
    return z;
  }
  Jet squareJ() const {
    Jet z = (*this) * (*this);
    z.c[0] = norm2(c[0]);
    return z;
  }
  // Chain rule: remove the lowest bit and distribute the other bits between f'
  // and d x.
  Jet compose(array<T, N + 1> v) const {
    Jet z;
    for (int d = N; d >= 0; --d) {
      Jet a(v[d]);
      for (int i = 1; i < (1 << N); i++)
        if (__builtin_popcount(i) <= N - d) {
          int mask = i & (i - 1);
          a.c[i] = z.c[0] * c[i];
          for (int j = mask; j; j = (j - 1) & mask)
            a.c[i] = a.c[i] + z.c[j] * c[i ^ j];
        }
      z = a;
    }
    return z;
  }
  Jet invsqrt() const {
    array<T, N + 1> v;
    v[0] = root(c[0]);
    if constexpr (N > 0) {
      T t = v[0] * v[0];
      for (int j = 1; j <= N; ++j)
        v[j] = v[j - 1] * t * T(I(Q(1 - 2 * j, 2)));
    }
    return compose(v);
  }
  Jet fun(int shift) const {
    array<T, N + 1> v;
    if constexpr (is_same_v<T, I>) {
      auto a = vals.at(c[0], N + shift);
      for (int j = 0; j <= N; j++)
        v[j] = (j % 2) ? -a[j + shift] : a[j + shift];
    } else {
      I rho = mag(Z(I(1)) - c[0]);
      if (mpfr_cmp_d(rho.h.x, 1.5) > 0)
        throw Split{};
      // real coefficients are positive in 1-g, absolute derivative sums at 3/2
      auto maxF = [&]() {
        array<I, 6> a;
        for (int j = 0; j <= 5; j++) {
          I t = vals.cf[96][j] * 5;
          for (int k = 96; k >= j; k--)
            t = t * rho + vals.cf[k][j];
          a[j] = top(t);
        }
        return a;
      }();
      for (int j = 0; j <= N; j++) {
        I m = maxF[j + shift];
        v[j] = Z(symmetric(m), m);
      }
    }
    return compose(v);
  }
};
struct Spec {
  int axis, kind, p, aux; // kind 0 direct, 1 rotation, 2 mixed, 3 integrated
                          // mixed, 4 integrated rotation
  string label;
  bool cap;
  array<I, 6> box;
  int cbits() const { return kind == 2 ? 2 : int(kind == 1); }
  int base() const { return max(C() ? cbits() : 0, int(R())); }
  bool C() const { return label != "R"; }
  bool R() const { return label != "C"; }
};
template <class T, int N> T eval(const Spec &e, T co, T sn, T cp, T sp) {
  using J = Jet<T, N>;
  const int phys = e.p >= 0 ? N - 1 : -1,
            av = e.aux >= 0 ? N - 1 - (phys >= 0) : -1;
  auto arg = [&](int j) {
    return J::var(e.box[j], (j == e.p ? phys : j == e.aux ? av : -1));
  };
  J s = arg(0), t = arg(1), r = arg(2), w = arg(3), a = arg(4), b = arg(5),
    one(T(I(1)));
  J L[3] = {one, s, s * t};
  int i = e.axis - 1, j = 1 - i;
  J zeta[3];
  zeta[i] = J(co);
  zeta[j] = J(sn * cp);
  zeta[2] = J(sn * sp);
  auto component = [&](bool shear) {
    bool mix = e.kind == 2 || e.kind == 3, rot = shear && e.kind == 1;
    J z = rot ? w * a : w;
    if constexpr (N > 0)
      if (rot)
        z.c[1] = T(I(1));
    J ca = (one + z.squareJ()).invsqrt(), sa = z * ca;
    J xi[3];
    xi[2] = zeta[2];
    if (mix) {
      xi[0] = zeta[0];
      xi[1] = zeta[1];
    } else {
      xi[i] = ca * zeta[i] - sa * zeta[j];
      xi[j] = sa * zeta[i] + ca * zeta[j];
    }
    J rr = r;
    if constexpr (N > 0)
      if (!shear)
        rr.c[1] = rr.c[1] + T(I(1));
    J q[3];
    q[i] = rr * ca;
    q[j] = rr * sa;
    if constexpr (N > 1)
      if (e.kind == 2 && shear) {
        q[0] = q[0] * a;
        q[1] = q[1] * b;
        q[0].c[1] = T(I(1));
        q[1].c[2] = T(I(1));
      }
    J k = one, D, S, V[3], U[3];
    for (int l = 0; l < 3; l++) {
      J v = xi[l] - q[l];
      if (!mix) {
        if (l == i)
          v = ca * (zeta[i] - rr) - sa * zeta[j];
        if (l == j)
          v = sa * (zeta[i] - rr) + ca * zeta[j];
      }
      V[l] = L[l] * v;
      U[l] = xi[l] * L[l].squareJ().invsqrt();
      D = D + V[l].squareJ();
      S = S + U[l].squareJ();
      if (mix)
        k = k - xi[l] * q[l];
    }
    if (!mix)
      k = one - zeta[i] * rr;
    I h = bottom(I(1) - e.box[2]);
    I floor = sq(h);
    if (e.cap)
      floor = e.box[2] * I(Q(1, 4096));
    lower(D.c[0], floor);
    lower(S.c[0], I(1) / sq(e.box[0] * e.box[1]));
    J d = D.invsqrt(), n = S.invsqrt(), g = k * d * n;
    J result;
    if (shear) {
      J M = V[0] * V[1] * d * d - U[0] * U[1] * n * n;
      result = k * g * g.fun(1) * M;
      if (e.kind != 2) {
        J A = (one + w.squareJ()) * r.squareJ().invsqrt().squareJ();
        if (!rot)
          A = A * w.squareJ().invsqrt();
        result = A * result;
      }
    } else
      result = k * g.fun(0) * r.squareJ().invsqrt();
    int mask = (1 << N) - 1;
    // Low bits carry only the derivatives internal to this component.
    int base = e.base(), take = shear ? e.cbits() : 1;
    if (base > N || take > base)
      throw logic_error("bit allocation");
    mask &= ~((1 << base) - 1);
    mask |= (1 << take) - 1;
    return result.c[mask];
  };
  T out;
  if (e.C())
    out = component(true);
  if (e.R() && e.aux < 0) {
    T v = component(false);
    out = e.label == "C-R" ? out - v : out + v;
  }
  return out * sn;
}
template <class T> T field(const Spec &e, T x, T y, T c, T s) {
  int d = (e.p >= 0) + (e.aux >= 0) + e.base();
  switch (d) {
  case 0:
    return eval<T, 0>(e, x, y, c, s);
  case 1:
    return eval<T, 1>(e, x, y, c, s);
  case 2:
    return eval<T, 2>(e, x, y, c, s);
  case 3:
    return eval<T, 3>(e, x, y, c, s);
  case 4:
    return eval<T, 4>(e, x, y, c, s);
  default:
    throw logic_error("jet");
  }
}
struct Pair {
  Z c, s;
};
struct Quad {
  Rule rule;
  int degree;
  I off, span;
  map<tuple<int, int, bool, int>, Pair> cache;
  Quad(int q, bool cap) : rule(q), degree(q) {
    if (cap) {
      I a(Q(1, 128));
      mpfr_asin(off.l.x, a.l.x, down);
      mpfr_asin(off.h.x, a.h.x, up);
      off = 2 * off / PI;
    }
    span = 1 - off;
  }
  Pair angle(Range a, bool phi, int n) {
    auto key = make_tuple(a.d, a.j, phi, n);
    auto it = cache.find(key);
    if (it != cache.end())
      return it->second;
    I m = phi ? a.mid() : off + span * a.mid(),
      h = phi ? a.half() : span * a.half();
    auto at = [&](bool cos) {
      if (n == -2)
        return complex_trig(m + symmetric(h * I(Q(5, 4))), h * PI * I(Q(3, 4)),
                            cos);
      return Z(trig(m + (n == -1 ? symmetric(h) : h * rule.nodes[n].z), cos));
    };
    return cache.emplace(key, Pair{at(true), at(false)}).first->second;
  }
  I major(const Spec &e, Panel p, bool theta) {
    Pair x = angle(p.theta, false, theta ? -2 : -1),
         y = angle(p.phi, true, theta ? -1 : -2);
    try {
      return mag(field(e, x.c, x.s, y.c, y.s));
    } catch (Split &) {
      return I(0);
    }
  }
  void run(Spec e) {
    I sum, Mx, My, fb;
    int fallback = 0, panels = 0;
    vector<Panel> stack;
    for (int i = 7; i >= 0; --i)
      for (int j = 7; j >= 0; --j)
        stack.push_back({{i, 3}, {j, 3}});
    while (!stack.empty()) {
      budget();
      Panel p = stack.back();
      stack.pop_back();
      I mx = major(e, p, true), my = major(e, p, false);
      I area = dyadic(1, p.theta.d + p.phi.d);
      if (!positive(mx) || !positive(my)) {
        bool t = !positive(mx) && (positive(my) || p.theta.d <= p.phi.d);
        Range a = t ? p.theta : p.phi;
        if (a.d < 12) {
          for (int side : {1, 0}) {
            Panel child = p;
            (t ? child.theta : child.phi) = a.child(side);
            stack.push_back(child);
          }
          continue;
        }
        Pair x = angle(p.theta, false, -1), y = angle(p.phi, true, -1);
        fb = fb + area * field(e, x.c.re, x.s.re, y.c.re, y.s.re);
        ++fallback;
      } else {
        I sub;
        for (int i = 0; i < degree; i++) {
          budget();
          Pair x = angle(p.theta, false, i);
          I row;
          for (int j = 0; j < degree; j++) {
            Pair y = angle(p.phi, true, j);
            row = row + rule.nodes[j].weight *
                            field(e, x.c.re, x.s.re, y.c.re, y.s.re);
          }
          sub = sub + rule.nodes[i].weight * row;
        }
        sum = sum + area * sub;
        Mx = Mx + area * mx;
        My = My + area * my;
      }
      ++panels;
    }
    I factor = PI * span / 2;
    cout << "{\"sum\":" << factor * sum << ",\"mx\":" << factor * Mx
         << ",\"my\":" << factor * My << ",\"fb\":" << factor * fb
         << ",\"panels\":" << panels << ",\"fallback\":" << fallback << "}"
         << endl;
  }
};
int main(int argc, char **argv) {
  try {
    if (argc != 7) {
      return 2;
    }
    cpu_limit = stod(argv[6]);
    int q = stoi(argv[1]);
    if (q != 6 && q != 10 && q != 14 && q != 16)
      return 2;
    Spec e;
    e.axis = stoi(argv[2]);
    e.kind = stoi(argv[3]);
    e.label = argv[4];
    e.cap = stoi(argv[5]);
    Quad quad(q, e.cap);
    while (cin >> e.p >> e.aux) {
      for (auto &v : e.box) {
        string l, h;
        if (!(cin >> l >> h))
          return 2;
        v = I(Q(l), Q(h));
      }
      quad.run(e);
    }
  } catch (const exception &e) {
    cerr << e.what() << endl;
    return 1;
  }
}
