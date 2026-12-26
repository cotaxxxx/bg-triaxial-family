import sys; sys.path.insert(0,'/home/claude/k1/base')
import angular as a
from flint import arb as A, acb as Z
x=A(1,2)                       # the interval [-1,3]
print('abs([-1,3]) =',abs(x),' lower =',abs(x).lower(),' lower^2 =',abs(x).lower()**2)
# real part contains 0, so |Re|^2 has true lower bound 0; imag = 0.4
v=(Z(A(0,1),A('0.4')),Z(0),Z(0))
print('good on a vector that is purely imaginary at an interior point:',a.good(v))
