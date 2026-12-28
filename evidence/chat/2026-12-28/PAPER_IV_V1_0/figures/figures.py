"""Figures of Paper IV (floating point, illustrations only; not used in the proof).
Run: python3 figures.py   (needs NumPy, SciPy, Matplotlib, Shapely and the font Noto Sans CJK JP; reads charts.json)"""
import json
import matplotlib; matplotlib.use("Agg")
import numpy as np, matplotlib.pyplot as plt
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import brentq
from matplotlib.lines import Line2D; from matplotlib.patches import Patch, Polygon
t,w=np.polynomial.legendre.leggauss(26); TH=[];WT=[]
for a,b in zip([0,.05,.2,.6,1.4],[.05,.2,.6,1.4,np.pi]): TH.append((a+b)/2+(b-a)/2*t);WT.append((b-a)/2*w)
TH=np.concatenate(TH);WT=np.concatenate(WT); ph=2*np.pi*np.arange(48)/48
C,S=np.cos(TH)[:,None],np.sin(TH)[:,None];cf,sf=np.cos(ph),np.sin(ph); WW=(WT*np.sin(TH))[:,None]/2/48
def grad(X,Y,l):
    r=np.hypot(X,Y); a,b=X/r,Y/r
    x0=C;x1=S*cf;x2=S*sf; xi=(a*x0-b*x1,b*x0+a*x1,x2); v=(xi[0]-X,xi[1]-Y,xi[2]);k=1-X*xi[0]-Y*xi[1]
    Lv=[p*q for p,q in zip(l,v)];n2=sum(p*p for p in Lv);m=np.sqrt(sum((p/q)**2 for p,q in zip(xi,l)))
    g=np.minimum(k/np.sqrt(n2)/m,1-1e-14);f=np.arccos(g);G=2*g*f/np.sqrt(1-g*g)
    return [float((WW*(xi[i]*(G-f*f)-k*l[i]*Lv[i]/n2*G)).sum()) for i in(0,1)]
class Flow:
    def __init__(s,y,z):
        s.y,s.z=y,z; R=np.concatenate([np.linspace(.03,.9,24),np.linspace(.92,.9995,14)]); Bt=np.linspace(2e-3,np.pi/2-2e-3,25)
        A=np.zeros((len(R),25));B=A.copy()
        for i,r in enumerate(R):
            for j,b in enumerate(Bt):
                gx,gy=grad(r*np.cos(b),r*np.sin(b),(1,y,z)); A[i,j]=gx/(r*np.cos(b));B[i,j]=gy/(r*np.sin(b))
        s.a,s.b=RectBivariateSpline(R,Bt,A),RectBivariateSpline(R,Bt,B)
        s.Tx,s.Ty=s.a(1,0)[0,0],s.b(1,np.pi/2)[0,0]; s.Ax,s.Ay=s.a(.03,0)[0,0],s.b(.03,np.pi/2)[0,0]
        s.rx=brentq(lambda r:s.a(r,0)[0,0],.03,.9995) if s.Ax>0>s.a(.9995,0)[0,0] else None
        s.ry=brentq(lambda r:s.b(r,np.pi/2)[0,0],.03,.9995) if s.Ay>0>s.b(.9995,np.pi/2)[0,0] else None
    def v(s,Q):
        r=np.clip(np.hypot(Q[...,0],Q[...,1]),.03,1); b=np.arctan2(abs(Q[...,1]),abs(Q[...,0]))
        return np.stack([-s.a.ev(r,b)*Q[...,0],-s.b.ev(r,b)*Q[...,1]/s.y**2],-1)
    def trace(s,q,sgn=1,h=.004,n=1200,stop=()):
        q=np.array(q,float);tr=[q.copy()]
        for _ in range(n):
            k=sgn*s.v(q);m=np.linalg.norm(k*[1,s.y])
            if m<2e-5: break
            k2=sgn*s.v(q+h/2*k/m); q2=q+h*k2/(np.linalg.norm(k2*[1,s.y])+1e-15); r=np.linalg.norm(q2)
            if r>=1: q=q+(q2-q)*(1-np.linalg.norm(q))/(r-np.linalg.norm(q));tr.append(q.copy());break
            q=q2;tr.append(q.copy())
            if r<.03 or any(np.linalg.norm(q-p)<.012 for p in stop): break
        return np.array(tr)
INC,OUTC,SEP,PK='#CFE0F0','#F6E3D4','#B5471F','#2F6EA8'
def basin(F,n=161):
    gx=np.linspace(-1,1,n);X,Y=np.meshgrid(gx,gx);ins=X**2+Y**2<1;Q=np.stack([X,Y],-1)[ins];st=np.zeros(len(Q),int)
    for _ in range(2500):
        a=st==0
        if not a.any():break
        q=Q[a];k=F.v(q);m=np.maximum(np.linalg.norm(k,axis=1),1e-9)[:,None];k2=F.v(q+.004*k/m);q=q+.008*k2/np.maximum(np.linalg.norm(k2,axis=1),1e-9)[:,None];r=np.linalg.norm(q,axis=1);s=st[a]
        s[r<.045]=1 if F.Ay>0 else 0
        s[r>=1]=2;Q[a]=q;st[a]=s
    if F.Ay<=0: st[:]=2
    B=np.full(X.shape,np.nan);B[ins]=st;return gx,B
def draw(ax,F,seeds,arrow=.5):
    y=F.y;gx,B=basin(F);el=Polygon(np.c_[np.cos(np.linspace(0,2*np.pi,300)),y*np.sin(np.linspace(0,2*np.pi,300))],fc='none',ec='none',transform=ax.transData);ax.add_patch(el)
    if np.nanmin(B)==np.nanmax(B): el.set_facecolor(INC if np.nanmin(B)==1 else OUTC);el.set_zorder(0)
    else:
        c=ax.contourf(gx,gx*y,np.where(np.isnan(B),2 if F.Tx<0 else B,B),levels=[.5,1.5,2.5],colors=[INC,OUTC],zorder=0);c.set_clip_path(el)
    P=[np.zeros(2)]+[np.array(p) for p in ([(F.rx,0),(-F.rx,0)] if F.rx else [])+([(0,F.ry),(0,-F.ry)] if F.ry else [])]
    for X,Y in seeds:
        for sx in(1,-1):
            for sy in(1,-1):
                T=np.vstack([F.trace((sx*X,sy*Y),-1,stop=P)[::-1],F.trace((sx*X,sy*Y),1,stop=P)[1:]]);ax.plot(T[:,0],T[:,1]*y,color='#5A6B7B',lw=.7,zorder=2)
                i=int(len(T)*arrow);j=min(i+2,len(T)-1)
                if j>i: ax.annotate('',(T[j,0],T[j,1]*y),(T[i,0],T[i,1]*y),arrowprops=dict(arrowstyle='-|>',color='#5A6B7B',lw=.6,mutation_scale=7),zorder=2)
    if F.ry:
        for sx in(1,-1):
            for sy in(1,-1):
                T=F.trace((sx*.006,sy*F.ry),-1,h=.003,n=3000,stop=P[1:3] if F.rx else ());
                if F.rx: T=np.vstack([T,(sx*F.rx,0)])
                ax.plot(T[:,0],T[:,1]*y,color=SEP,lw=2,zorder=3)
        ax.plot([0,0],[y*F.ry,-y*F.ry],'X',color=SEP,ms=8,mec='w',ls='none',zorder=5)
    elif F.Ay<=0<F.Ax:
        e=F.rx or 1;ax.plot([-e,e],[0,0],color=SEP,lw=2,zorder=3)
    if F.rx: ax.plot([F.rx,-F.rx],[0,0],'^',color=PK,ms=8,mec='w',ls='none',zorder=5)
    ax.plot(0,0,'o' if F.Ay>0 else 'X' if F.Ax>0 else '^',color='k' if F.Ay>0 else SEP if F.Ax>0 else PK,ms=8,mec='w',zorder=6)
    s=np.linspace(0,2*np.pi,300);ax.plot(np.cos(s),y*np.sin(s),'k-',lw=1.2,zorder=4);ax.set_aspect('equal');ax.axis('off');ax.set_xlim(-1.06,1.06);ax.set_ylim(-1.0,1.0)
plt.rcParams.update({'font.family':['Noto Sans CJK JP'],'pdf.fonttype':42,'font.size':8,'axes.titlesize':9,'axes.labelsize':9,'legend.fontsize':8,'xtick.labelsize':8,'ytick.labelsize':8,'axes.spines.top':False,'axes.spines.right':False,'savefig.bbox':'tight'})
zc=brentq(lambda z:grad(.9999,1e-9,(1,.8,z))[0],1.9,2.8)
from shapely.geometry import Polygon as SP, box
from shapely.ops import unary_union
ch=json.load(open('charts.json'))
def curve(c,a,b,key): return np.array([a]+sorted([(p,q) for p,q,_,_ in ch[c]],key=key)+[b])
cp=(1,4.7244);bp=(1,2.06538)
Z1=curve('Z1',(.40796,1),cp,lambda p:p[1]);D1=curve('D1',(.64355,1),bp,lambda p:p[1]);Z2=curve('Z2',(.25,5.93),cp,lambda p:p[0]);D2=curve('D2',(.25,2.335),bp,lambda p:p[0])
D=box(5/16,1,1,6)
def P(a): return SP(a).buffer(0).intersection(D)
right=P(np.vstack([D1,[(1.0,1)]]))                     # T_y>0
s=P(np.vstack([D1,Z1[::-1]])); above2=P(np.vstack([D2,[(1,6),(.25,6)]])); aboveZ2=P(np.vstack([Z2,[(1,6),(.25,6)]]))
ring=s.intersection(above2); band=s.difference(above2); only=aboveZ2; axis=D.difference(unary_union([right,s,aboveZ2]))
cut=lambda a:a[a[:,0]>=5/16-.004]
# ---- en
leg=[Patch(fc=INC,label='goes to the centre'),Patch(fc=OUTC,label='leaves through the rim'),Line2D([],[],color=SEP,lw=2,label='divide'),Line2D([],[],marker='o',color='k',ls='none',label='minimum'),Line2D([],[],marker='X',color=SEP,ls='none',label='saddle'),Line2D([],[],marker='^',color=PK,ls='none',label='maximum')]
s0=[(.3,.12),(.55,.12),(.3,.5),(.15,.75),(.55,.6),(.78,.3)]
six=[('(a) whole disk',.95,1.2,[(.2,.5),(.5,.5),(.6,.2),(.4,.8),(.8,.45)]),('(b) band',.55,1.5,[(.5,.2),(.5,.4),(.5,.75),(.25,.85),(.8,.5)]),('(c) inside of the ring',.8,3.,[(.4,.12),(.4,.3),(.35,.62),(.2,.8),(.65,.55),(.93,.15)]),('(d1) segment between the maxima',.5,3.5,[(.25,.2),(.5,.2),(.72,.2),(.9,.12)]),('(d2) whole middle axis',.35,1.3,[(.3,.25),(.55,.3),(.8,.3)]),('(e) centre only',.7,5.8,[(.12,.2),(.3,.2),(.45,.12),(.7,.1)])]
Fs={}
fig,axs=plt.subplots(2,3,figsize=(6.9,4.7))
for ax,(ti,y,z,sd) in zip(axs.flat,six):
    F=Flow(y,z);Fs[y,z]=F;draw(ax,F,sd);ax.set_title(f'{ti}\ny = {y:g}, z = {z:g}',loc='center');print(ti,y,z,'A',round(F.Ax,3),round(F.Ay,3),'T',round(F.Tx,3),round(F.Ty,3),'rx',F.rx,'ry',F.ry)
fig.legend(handles=leg,loc='lower center',ncol=6,frameon=False,columnspacing=1.2,handletextpad=.4);fig.subplots_adjust(left=.01,right=.99,top=.9,bottom=.08,wspace=.03,hspace=.24)
fig.savefig('p4en_fig1_flows.pdf');plt.close(fig)
from shapely.geometry import Polygon as SP, box, Point
from shapely.ops import unary_union
fig,axs=plt.subplots(1,3,figsize=(6.9,2.9))
for ax,(ti,z,sd) in zip(axs,[('(c) closed ring',2.7,[(.4,.15),(.4,.4),(.3,.8),(.7,.55)]),('(b) $T_x$ = 0: touches the end',zc,[(.45,.15),(.45,.4),(.3,.85),(.75,.5)]),('(b) $T_x$ > 0: reaches the rim',1.95,[(.45,.2),(.45,.5),(.25,.92),(.8,.52)])]):
    F=Flow(.8,z)
    if '= 0' in ti: F.rx=None;ax.plot([1,-1],[0,0],'o',mfc='w',mec=SEP,mew=1.6,ms=8,zorder=8,clip_on=False)
    draw(ax,F,sd);ax.set_ylim(-.86,.86);ax.set_title(f'{ti}\ny = 0.8, z = {z:.2f}',loc='center')
fig.legend(handles=leg,loc='lower center',ncol=6,frameon=False,columnspacing=1.2,handletextpad=.4);fig.subplots_adjust(left=.01,right=.99,top=.82,bottom=.12,wspace=.03)
fig.savefig('p4en_fig3_cut.pdf');plt.close(fig)
fig,ax=plt.subplots(figsize=(4.9,4.4))
for g,c in ((right,'#CFE0F0'),(band,'#8FB6D9'),(ring,'#3F78AB'),(axis,'#F6E3D4'),(only,'#EDEDED')):
    for h in getattr(g,'geoms',[g]):
        if h.geom_type=='Polygon': ax.add_patch(Polygon(np.array(h.exterior.coords),fc=c,ec='none'))
for a,l in ((Z1,'-'),(Z2,'-'),(D1,'--'),(D2,'--')): ax.plot(*cut(a).T,'k'+l,lw=1.4)
for x,y,t,c in ((.92,1.40,'(a) whole disk',"k"),(.70,1.75,'(b) band','k'),(.86,2.75,'(c) inside of the ring','w'),(.462,3.9,'(d1) between the maxima','k'),(.405,1.75,'(d2) whole axis','k'),(.84,5.6,'(e) centre only','k')): ax.text(x,y,t,ha='center',va='center',fontsize=9,color=c,fontweight='bold')
for (x,y),t,d in (((.40796,1),'$c_o$',(-13,5)),((.64355,1),'$b_o$',(-13,5)),(bp,'$b_p$',(5,-3)),(cp,'$c_p$',(5,-3))):
    ax.plot(x,y,'ks',ms=4.5,clip_on=False,zorder=5);ax.annotate(t,(x,y),xytext=d,textcoords='offset points',fontsize=9)
ax.plot(.63817,2.2966,'*',color='k',ms=10,zorder=5);ax.annotate('X',(.63817,2.2966),xytext=(-3,8),textcoords='offset points',fontsize=9)
for x,y,t in ((.655,3.7,'$Z_1$: $A_y$ = 0'),(.735,1.05,'$\\partial_1$: $T_y$ = 0'),(.36,5.6,'$Z_2$: $A_x$ = 0'),(.36,2.5,'$\\partial_2$: $T_x$ = 0')): ax.text(x,y,t,fontsize=9)
ax.set_xlim(5/16,1);ax.set_ylim(1,6);ax.set_xlabel('short semi-axis y (middle semi-axis = 1)');ax.set_ylabel('long semi-axis z')
fig.savefig('p4en_fig2_map.pdf');plt.close(fig)
# ---- ja
leg=[Patch(fc=INC,label='中心へ集まる'),Patch(fc=OUTC,label='縁へ出る'),Line2D([],[],color=SEP,lw=2,label='分水嶺'),Line2D([],[],marker='o',color='k',ls='none',label='谷底'),Line2D([],[],marker='X',color=SEP,ls='none',label='峠'),Line2D([],[],marker='^',color=PK,ls='none',label='山')]
s0=[(.3,.12),(.55,.12),(.3,.5),(.15,.75),(.55,.6),(.78,.3)]
six=[('(a) 円板の全体',.95,1.2,[(.2,.5),(.5,.5),(.6,.2),(.4,.8),(.8,.45)]),('(b) 帯',.55,1.5,[(.5,.2),(.5,.4),(.5,.75),(.25,.85),(.8,.5)]),('(c) 輪の内側',.8,3.,[(.4,.12),(.4,.3),(.35,.62),(.2,.8),(.65,.55),(.93,.15)]),('(d1) 山と山の間の線分',.5,3.5,[(.25,.2),(.5,.2),(.72,.2),(.9,.12)]),('(d2) 中間軸の全体',.35,1.3,[(.3,.25),(.55,.3),(.8,.3)]),('(e) 中心だけ',.7,5.8,[(.12,.2),(.3,.2),(.45,.12),(.7,.1)])]
Fs={}
fig,axs=plt.subplots(2,3,figsize=(6.9,4.7))
for ax,(ti,y,z,sd) in zip(axs.flat,six):
    F=Flow(y,z);Fs[y,z]=F;draw(ax,F,sd);ax.set_title(f'{ti}\ny = {y:g}, z = {z:g}',loc='center');print(ti,y,z,'A',round(F.Ax,3),round(F.Ay,3),'T',round(F.Tx,3),round(F.Ty,3),'rx',F.rx,'ry',F.ry)
fig.legend(handles=leg,loc='lower center',ncol=6,frameon=False,columnspacing=1.2,handletextpad=.4);fig.subplots_adjust(left=.01,right=.99,top=.9,bottom=.08,wspace=.03,hspace=.24)
fig.savefig('paper4_fig1_flows.pdf');plt.close(fig)
from shapely.geometry import Polygon as SP, box, Point
from shapely.ops import unary_union
fig,axs=plt.subplots(1,3,figsize=(6.9,2.9))
for ax,(ti,z,sd) in zip(axs,[('(c) 閉じた輪',2.7,[(.4,.15),(.4,.4),(.3,.8),(.7,.55)]),('(b) $T_x$ = 0：端に触れる',zc,[(.45,.15),(.45,.4),(.3,.85),(.75,.5)]),('(b) $T_x$ > 0：縁まで届く',1.95,[(.45,.2),(.45,.5),(.25,.92),(.8,.52)])]):
    F=Flow(.8,z)
    if '= 0' in ti: F.rx=None;ax.plot([1,-1],[0,0],'o',mfc='w',mec=SEP,mew=1.6,ms=8,zorder=8,clip_on=False)
    draw(ax,F,sd);ax.set_ylim(-.86,.86);ax.set_title(f'{ti}\ny = 0.8, z = {z:.2f}',loc='center')
fig.legend(handles=leg,loc='lower center',ncol=6,frameon=False,columnspacing=1.2,handletextpad=.4);fig.subplots_adjust(left=.01,right=.99,top=.82,bottom=.12,wspace=.03)
fig.savefig('paper4_fig3_cut.pdf');plt.close(fig)
fig,ax=plt.subplots(figsize=(4.9,4.4))
for g,c in ((right,'#CFE0F0'),(band,'#8FB6D9'),(ring,'#3F78AB'),(axis,'#F6E3D4'),(only,'#EDEDED')):
    for h in getattr(g,'geoms',[g]):
        if h.geom_type=='Polygon': ax.add_patch(Polygon(np.array(h.exterior.coords),fc=c,ec='none'))
for a,l in ((Z1,'-'),(Z2,'-'),(D1,'--'),(D2,'--')): ax.plot(*cut(a).T,'k'+l,lw=1.4)
for x,y,t,c in ((.92,1.40,'(a) 円板の全体',"k"),(.70,1.75,'(b) 帯','k'),(.845,3.0,'(c) 輪の内側','w'),(.45,3.9,'(d1) 山と山の間','k'),(.392,1.75,'(d2) 軸の全体','k'),(.84,5.6,'(e) 中心だけ','k')): ax.text(x,y,t,ha='center',va='center',fontsize=9,color=c,fontweight='bold')
for (x,y),t,d in (((.40796,1),'$c_o$',(-13,5)),((.64355,1),'$b_o$',(-13,5)),(bp,'$b_p$',(5,-3)),(cp,'$c_p$',(5,-3))):
    ax.plot(x,y,'ks',ms=4.5,clip_on=False,zorder=5);ax.annotate(t,(x,y),xytext=d,textcoords='offset points',fontsize=9)
ax.plot(.63817,2.2966,'*',color='k',ms=10,zorder=5);ax.annotate('X',(.63817,2.2966),xytext=(-3,8),textcoords='offset points',fontsize=9)
for x,y,t in ((.655,3.7,'$Z_1$：$A_y$ = 0'),(.735,1.05,'$\\partial_1$：$T_y$ = 0'),(.36,5.6,'$Z_2$：$A_x$ = 0'),(.36,2.5,'$\\partial_2$：$T_x$ = 0')): ax.text(x,y,t,fontsize=9)
ax.set_xlim(5/16,1);ax.set_ylim(1,6);ax.set_xlabel('短い半軸 y（中間の半軸を 1 とする）');ax.set_ylabel('長い半軸 z')
fig.savefig('paper4_fig2_map.pdf');plt.close(fig)
