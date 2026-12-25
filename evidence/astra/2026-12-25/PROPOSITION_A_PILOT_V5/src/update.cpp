#include "v2/driver.hpp"
// Q = zero E and expanded fourth derivative. P/PE = point-only updates.
int main(int argc, char **argv) try {
  if (argc != 10)
    return 2;
  int i = std::stoi(argv[1]), q = std::stoi(argv[2]);
  array<Q, 6> b;
  for (int j = 0; j < 6; j++) {
    b[j] = Q(argv[3 + j]);
    b[j].canonicalize();
  }
  string mode = argv[9];
  if ((i != 1 && i != 2) || (q != 10 && q != 14 && q != 16) || b[0] < 1 ||
      b[1] > Q(16, 5) || b[2] < 1 || b[3] > 6 || b[4] < 0 || b[5] > Q(1, 4) ||
      b[0] > b[1] || b[2] > b[3] || b[4] > b[5])
    return 2;
  Constants c(i == 1 ? Q(1) : b[1]);
  Fields f;
  if (mode == "Q") {
    I s(b[0], b[1]), t(b[2], b[3]);
    f["A"] = integral(i, s, t, 0, 0, q, 0, Quantity::E2, c, f, "zero");
    f["I4"] = integral(i, s, t, 0, b[5], q, 0, Quantity::E4, c, f, "center");
  } else if (mode == "P" || mode == "PE") {
    I s(Q((b[0] + b[1]) / 2)), t(Q((b[2] + b[3]) / 2));
    Q r = (b[4] + b[5]) / 2;
    if (mode == "P") {
      if (b[4] == 0)
        return 2;
      f["g"] = integral(i, s, t, r, r, q, 0, Quantity::G, c, f, "center");
    }
    f["e2"] = integral(i, s, t, r, r, q, 0, Quantity::E2, c, f, "center");
  } else
    return 2;
  std::cout << "{";
  for (auto &v : f)
    std::cout << "\"" << v.first << "\":" << v.second << ",";
  std::cout << "\"_integrals\":{";
  bool comma = false;
  for (auto &v : records) {
    if (comma)
      std::cout << ",";
    comma = true;
    std::cout << "\"" << v.first << "\":" << v.second;
  }
  std::cout << "}}\n";
  return 0;
} catch (const std::domain_error &e) {
  std::cerr << e.what();
  return 3;
} catch (const std::exception &e) {
  std::cerr << e.what();
  return 2;
}
