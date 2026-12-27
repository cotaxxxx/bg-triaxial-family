import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from constants import *
for eps in (1/512,1/64):
    best=None
    c0=ang(5/16,eps)[0]
    for nc in range(c0,c0+4):
        y=shp(5/16,1,1,0,Lb(nc),nc,eps); z=shp(1,6,0,3.2,Lb(nc)*Lb(y[0]),nc,eps); t=nc*y[0]*z[0]
        if best is None or t<best[0]: best=(t,nc,y,z)
    print(eps,best)
print("audit's proposal M=2^14, eps 1/64:",[need(2**14,1.6,1,1/64),need(2**14,2.1,11,1/64),need(2**14,1.7,121,1/64)])
