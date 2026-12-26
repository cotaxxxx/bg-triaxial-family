from angular import *
parts=list(cells())
assert len(parts)==4 and set(parts)=={(-1,-1),(-1,1),(1,-1),(1,1)}
for ext in (False,True):
    h=F(5,4) if ext else F(1)
    for side in (-1,1):
        q=arg(A(0),A(1),ext,side)
        for x in [0,side*h]:
            for y in [-1,1]:
                assert q.contains(Z(A(x),A(y*3)/4 if ext else 0))
for fail in parts:
    def invalid(i,j):
        return None if (i,j) in [(0,0),fail] else A(1)
    assert certify(invalid) is None
assert not good([Z(1,F(1,2)),Z(0),Z(0)])
assert not good([Z(0,1),Z(0),Z(0)])
assert not good([Z(1,A(0,1)),Z(0),Z(0)])
assert certify(panel,A(3)/4,False,2*pi,A('0.5'),pi/4,A('0.1'),0) is None
print('Closed cells, every missing quadrant, threshold equality, imaginary vectors, outer singularity: OK')
