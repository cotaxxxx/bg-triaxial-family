import sys, os; sys.argv=['x','1','0']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'stage1_check.py')).read().split('# (i)')[0])
a=np.log([1,1.4,60.]);a-=a.mean()
q=solve_ivp(lambda T,y:-g(y),(0,4),a,rtol=1e-10,atol=1e-12,dense_output=True)
def A1(b,s): return A2(np.array([b[1],b[0],b[2]]),s)
def root(b,i):
    f=lambda s:(A2 if i==2 else A1)(b,s)-(B(1-s) if s<1 else .5)
    if f(0)<=0: return 'none(unborn)'
    if f(1.)>=0: return 'none(left)'
    return round(brentq(f,1e-6,1-1e-12)**.5,3)
for T in (1.0,1.64,2.1,2.63,4.0):   # the five moments of Figure 1
    b=q.sol(T); print(T,np.exp(b-b[0]).round(3),'mid',root(b,2),'short',root(b,1))
