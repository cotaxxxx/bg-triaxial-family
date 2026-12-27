import json,numpy as np,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Ellipse,Polygon
plt.rcParams.update({'font.family':'Noto Sans CJK JP','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none'})
ch=json.load(open('charts.json'))
def curve(c,first,last,key):
    p=sorted([(a,b) for a,b,_,_ in ch[c]],key=key); return np.array([first]+p+[last])
cp=(1,4.7244);bp=(1,2.06538)
Z1=curve('Z1',(.40796,1),cp,lambda p:p[1]); D1=curve('D1',(.64355,1),bp,lambda p:p[1])
Z2=curve('Z2',(.25,5.93),cp,lambda p:p[0]); D2=curve('D2',(.25,2.335),bp,lambda p:p[0])
C={1:'#eef3f8',3:'#9fc0dd',5:'#3f78ab'}
fig,ax=plt.subplots(figsize=(5.6,4.9))
ax.add_patch(Polygon([(5/16,1),(1,1),(1,6),(5/16,6)],fc=C[1],ec='none'))
short=np.vstack([D1,Z1[::-1]]); mid=np.vstack([D2,Z2[::-1]])
clip=plt.Rectangle((5/16,1),11/16,5,transform=ax.transData)
from shapely.geometry import Polygon as SP,box
S=SP(short).buffer(0).intersection(box(5/16,1,1,6)); M=SP(mid).buffer(0).intersection(box(5/16,1,1,6)); B=S.intersection(M)
for g,c in ((S,3),(M,3),(B,5)): ax.add_patch(Polygon(np.array(g.exterior.coords),fc=C[c],ec='none'))
def cut(a): return a[a[:,0]>=5/16-.004]
ax.plot(*cut(Z1).T,'k-',lw=1.6);ax.plot(*cut(Z2).T,'k-',lw=1.6);ax.plot(*cut(D1).T,'k--',lw=1.6);ax.plot(*cut(D2).T,'k--',lw=1.6)
for x,y,t,c in ((.93,1.25,'1','k'),(.70,1.72,'3','k'),(.375,1.6,'1','k'),(.87,3.05,'5','w'),(.45,3.9,'3','k'),(.75,5.62,'1','k')): ax.text(x,y,t+'個',ha='center',va='center',fontsize=13,color=c,fontweight='bold')
for (x,y),t,d in (((.40796,1),'$c_o$',(-14,6)),((.64355,1),'$b_o$',(-14,6)),(bp,'$b_p$',(6,-3)),(cp,'$c_p$',(6,-3))):
    ax.plot(x,y,'ks',ms=5,clip_on=False,zorder=5); ax.annotate(t,(x,y),xytext=d,textcoords='offset points',fontsize=10)
ax.plot(.63817,2.2966,'*',color='k',ms=11,zorder=5); ax.annotate('X',(.63817,2.2966),xytext=(-3,9),textcoords='offset points',fontsize=10)
for x,y,t in ((.765,3.5,'$Z_1$'),(.88,1.42,'$\\partial_1$'),(.40,5.62,'$Z_2$'),(.40,2.42,'$\\partial_2$')): ax.text(x,y,t,fontsize=11,bbox=dict(fc='none',ec='none'))
ax.set_xlim(5/16,1);ax.set_ylim(1,6);ax.set_xlabel('短い半軸 y（中間の半軸を 1 とする）');ax.set_ylabel('長い半軸 z')
fig.savefig('paper3_fig1_count.pdf',bbox_inches='tight');fig.savefig('fig1.png',dpi=130,bbox_inches='tight')
# fig 2
from chk import grad
from scipy.optimize import brentq
def r0(i,l,a=.03,b=.97):
    f=lambda r:grad(r*np.eye(3)[i],np.array(l))[i]; return brentq(f,a,b)
fig,axs=plt.subplots(1,5,figsize=(7.4,2.35),gridspec_kw=dict(width_ratios=[1.45,1,1,1,1]))
a=axs[0]; th=np.linspace(0,2*np.pi,200)
Rz=2.2;yy=.75; # long axis horizontal
a.add_patch(Ellipse((0,0),2*Rz,2*1.0,fc='#f4f4f4',ec='k',lw=1.1)); a.add_patch(Ellipse((0,0),.62,2.0,fc=C[3],ec='k',lw=1))
a.annotate('',(2.75,0),(-2.75,0),arrowprops=dict(arrowstyle='<->',lw=.7,color='#555')); a.text(1.75,-1.35,'最長軸',ha='center',fontsize=7.5)
a.annotate('円板 Δ',(.18,.62),(.95,1.28),fontsize=8,arrowprops=dict(arrowstyle='-',lw=.7)); a.set_xlim(-2.85,2.85);a.set_ylim(-1.6,1.6);a.set_title('最長軸に垂直な切り口',fontsize=8.5)
for a,(y,z,t) in zip(axs[1:],((.35,1.2,'1個'),(.4,4.,'3個'),(.8,3.0,'5個'),(1.,3.,'中心と停留円'))):
    a.add_patch(Ellipse((0,0),2,2*y,fc='#eef3f8',ec='k',lw=1)); a.plot([-1,1],[0,0],color='#999',lw=.6);a.plot([0,0],[-y,y],color='#999',lw=.6)
    pts=[(0,0)]; l=(1,y,z)
    if y==1:
        r=r0(0,l); a.plot(r*np.cos(th),r*np.sin(th),color='#b3401f',lw=1.8)
    else:
        for i in (0,1):
            try: r=r0(i,l)
            except ValueError: continue
            p=(r,0) if i==0 else (0,r*y); pts+=[p,(-p[0],-p[1])]
    a.plot(*zip(*pts),'o',color='#b3401f',ms=5); a.set_xlim(-1.12,1.12);a.set_ylim(-1.25,1.25);a.set_title(t,fontsize=8.5); a.text(0,-1.5,f'y = {y:g}, z = {z:g}',ha='center',fontsize=7.5)
    print(y,z,pts, r if y==1 else '')
for a in axs: a.set_aspect('equal');a.axis('off')
fig.tight_layout(w_pad=.3);fig.savefig('paper3_fig2_disk.pdf',bbox_inches='tight');fig.savefig('fig2.png',dpi=140,bbox_inches='tight')
