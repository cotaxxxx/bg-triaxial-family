// Test adapter. Include exactly the selected kernel; do not copy its field or
// jet code.
#include <iostream>
#define main kernel_entry
#include "p.cpp"
#undef main
int main() {
  int axis, kind, p, d;
  std::string name;
  while (std::cin >> axis >> kind >> name >> p >> d) {
    Spec e;
    e.axis = axis;
    e.kind = kind;
    e.label = name;
    e.p = p;
    e.aux = d;
    e.cap = false;
    for (auto &v : e.box) {
      std::string s;
      std::cin >> s;
      v = I(Q(s));
    }
    std::cout << field(e, I(Q(3, 5)), I(Q(4, 5)), I(Q(5, 13)), I(Q(12, 13)))
              << std::endl;
  }
}
