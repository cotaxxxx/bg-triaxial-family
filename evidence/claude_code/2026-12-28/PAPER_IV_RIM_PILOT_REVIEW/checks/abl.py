from tight import *; from concurrent.futures import ProcessPoolExecutor; import time
PTS=[("1/3","3/4",2),("1/5","1/3",5),("99/100","1/3",5),("-99/100","1/3",5),("1/5","1/3","3/2"),("1/5","9/10","3/2"),("1/5","9/10",5)]
V=[("ball trig, ball Re g",dict(trig="ball",reg="ball",fb="2pi")),("end trig, ball Re g",dict(trig="end",reg="ball",fb="2pi")),("ball trig, polar Re g",dict(trig="ball",reg="polar",fb="2pi")),("end trig, polar Re g",dict(fb="2pi")),("  + pi bounds",dict())]
def f(a): t=time.process_time(); r=count(a[0],form=a[1],**a[2]); return (r[:4] if r!="over" else (0,0,{},{})),time.process_time()-t
if __name__=="__main__":
    J=[(p,fo,v) for fo in "A8" for _,v in V for p in PTS]
    with ProcessPoolExecutor(4) as x: R=list(x.map(f,J))
    i=0
    for fo in "A8":
        for nm,_ in V:
            r=R[i:i+7]; i+=7; print(fo,"%-24s"%nm,"leaves",[a[0][0] for a in r],"evals/1000",[round(a[0][1]/1000) for a in r],"cert s %.1f"%(sum(a[1] for a in r)/7))
        print("   last:",[a[0][2:] for a in r])
