import sys, os; sys.argv=['x','1','0']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'stage1_check.py')).read().split('# (i)')[0])
# velocity-zero case, d=3 middle axis: b=0 shapes; derivative of A_2(s) along the flow by differencing
for h in (.02,.2,1,2,4):
    a=np.array([-h,0.,h]); v=g(a); e=1e-6/np.abs(v).max(); print('h',h,'g_2 %.1e'%v[1],[float('%.4g'%((A2(a-e*v,s)-A2(a+e*v,s))/(2*e))) for s in (0,.5,1.)])
