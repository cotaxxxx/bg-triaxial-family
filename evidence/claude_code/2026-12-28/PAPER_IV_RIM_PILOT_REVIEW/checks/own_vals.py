from soundness import K, gauss; from fractions import Fraction as F
def tot(p,n=4,m=40): return sum(gauss(p,(F(i,n),F(i+1,n),F(j,n),F(j+1,n)),m) for i in range(n) for j in range(n))
iv={("1/3","3/4",2):(-.44550,6.5e-6,4.6e-6),("1/2","1",2):(-.39544,3.88e-6,2.58e-6)}
for p,(m,*r) in iv.items(): v=tot(p); print(p,"own (A)/h %.9f"%v,"inside bundle balls",[abs(v-m)<=x for x in r])
for e in (1e-2,1e-3,1e-4): print("c=1-e, e=%g: own (A)/h %.8f"%(e,tot((F(1)-F(str(e)),"3/4",2))))
print("bundle axis balls -0.46608 +/- 2.17e-6")
