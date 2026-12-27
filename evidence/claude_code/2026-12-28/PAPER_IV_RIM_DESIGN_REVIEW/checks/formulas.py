from design_formulas import *; import own_rim as rim
print("formula check: own S | design (8) | design (7) | finite difference of (5) ; R own, R (5)")
for b,y,z in ((.7,.6,2.),(.3,.35,5.),(1.2,.9,1.1),(.05,.5,3.),(1.5,.3125,6.),(.8,1-1e-9,2.5)):
    nf=300; o=rim.parts(b,y,z,70,600); c,h=np.cos(2*b),np.sin(2*b); e=1e-4; d=1/y**2-1
    fd=(R(np.cos(2*b+2*e),np.sin(2*b+2*e),y,z,70,nf)-R(np.cos(2*b-2*e),np.sin(2*b-2*e),y,z,70,nf)).real/(2*e*d*h) if d>1e-3 else np.nan
    print((b,y,z),"%.10f %.10f %.10f %.7f ; %.10f %.10f"%(o[3]/h,K8(c,h,y,z,70,nf).real,K7(c,h,y,z,70,nf).real,fd,o[2],R(c,h,y,z,70,nf).real))
print("axes and y=1 by (7): own limit | (7)")
for b0,c in ((1e-4,1.),(np.pi/2-1e-4,-1.)):
    for y,z in ((.5,3.),(.9,1.)): o=rim.parts(b0,y,z,70,600); print(c,y,z,"%.8f %.8f"%(o[3]/np.sin(2*b0),K7(c,0.,y,z,70,300).real))
print("y=1:",[K7(c,np.sqrt(1-c*c),1.,2.5).real for c in (-1,0,.5,1)],"ball",K7(.3,np.sqrt(.91),1.,1.).real,(np.pi**2-32)/128)
