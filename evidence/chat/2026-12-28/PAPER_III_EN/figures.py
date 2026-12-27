"""Draw the four figures of the paper (floating point, illustrations only). Run: python3 figures.py
Needs numpy, scipy, matplotlib, shapely."""
import json,numpy as np,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Ellipse,Polygon
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none'})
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
for x,y,t,c in ((.93,1.25,'1','k'),(.70,1.72,'3','k'),(.375,1.6,'1','k'),(.87,3.05,'5','w'),(.45,3.9,'3','k'),(.75,5.62,'1','k')): ax.text(x,y,t,ha='center',va='center',fontsize=13,color=c,fontweight='bold')
for (x,y),t,d in (((.40796,1),'$c_o$',(-14,6)),((.64355,1),'$b_o$',(-14,6)),(bp,'$b_p$',(6,-3)),(cp,'$c_p$',(6,-3))):
    ax.plot(x,y,'ks',ms=5,clip_on=False,zorder=5); ax.annotate(t,(x,y),xytext=d,textcoords='offset points',fontsize=10)
ax.plot(.63817,2.2966,'*',color='k',ms=11,zorder=5); ax.annotate('X',(.63817,2.2966),xytext=(-3,9),textcoords='offset points',fontsize=10)
for x,y,t in ((.765,3.5,'$Z_1$'),(.88,1.42,'$\\partial_1$'),(.40,5.62,'$Z_2$'),(.40,2.42,'$\\partial_2$')): ax.text(x,y,t,fontsize=11,bbox=dict(fc='none',ec='none'))
ax.set_xlim(5/16,1);ax.set_ylim(1,6);ax.set_xlabel('short semi-axis y (middle semi-axis = 1)');ax.set_ylabel('long semi-axis z')
fig.savefig('p3en_fig1_count.pdf',bbox_inches='tight')
# fig 2
from chk import grad
from scipy.optimize import brentq
def r0(i,l,a=.03,b=.97):
    f=lambda r:grad(r*np.eye(3)[i],np.array(l))[i]; return brentq(f,a,b)
fig,axs=plt.subplots(1,5,figsize=(7.4,2.35),gridspec_kw=dict(width_ratios=[1.45,1,1,1,1]))
a=axs[0]; th=np.linspace(0,2*np.pi,200)
Rz=2.2;yy=.75; # long axis horizontal
a.add_patch(Ellipse((0,0),2*Rz,2*1.0,fc='#f4f4f4',ec='k',lw=1.1)); a.add_patch(Ellipse((0,0),.62,2.0,fc=C[3],ec='k',lw=1))
a.annotate('',(2.75,0),(-2.75,0),arrowprops=dict(arrowstyle='<->',lw=.7,color='#555')); a.text(1.75,-1.35,'longest axis',ha='center',fontsize=7.5)
a.annotate('disk Δ',(.18,.62),(.95,1.28),fontsize=8,arrowprops=dict(arrowstyle='-',lw=.7)); a.set_xlim(-2.85,2.85);a.set_ylim(-1.6,1.6);a.set_title('section perpendicular\nto the longest axis',fontsize=8.5)
for a,(y,z,t) in zip(axs[1:],((.35,1.2,'1 point'),(.4,4.,'3 points'),(.8,3.0,'5 points'),(1.,3.,'centre and\nstationary circle'))):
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
fig.tight_layout(w_pad=.3);fig.savefig('p3en_fig2_disk.pdf',bbox_inches='tight')

plt.close('all')
# figure 3
from chk import grad
def root(i,y):
    ff=lambda r:grad(r*np.eye(3)[i],np.array([1,y,3.]))[i]
    try: return brentq(ff,.02,.98)
    except ValueError: return np.nan
blue,red='#2f6ea8','#b3401f'
ys=np.r_[np.linspace(.3125,1,42),np.linspace(.7485,.78,8)]; ys.sort()
Mx=np.array([root(0,y) for y in ys]); Sh=np.array([root(1,y) for y in ys]); ok=np.isfinite(Sh)
y0=brentq(lambda y:grad(np.array([0,1e-3,0]),np.array([1,y,3.]))[1],.6,.9); print('y0',y0)
th=np.linspace(0,2*np.pi,200)
fig=plt.figure(figsize=(7.2,4.7)); gs=fig.add_gridspec(2,4,height_ratios=[1,1.35],hspace=.12)
for j,(y,t) in enumerate(((1,'spheroid: centre and circle'),(.9,'triaxial: 5 points'),(.8,'triaxial: 5 points'),(.6,'triaxial: 3 points'))):
    ax=fig.add_subplot(gs[0,j]); c_=(y*3)**(-1/3)
    ax.fill(c_*np.cos(th),c_*y*np.sin(th),fc='#eef3f8',ec='k',lw=1); r=root(0,y)
    if y==1: ax.plot(c_*r*np.cos(th),c_*r*np.sin(th),color='#555',lw=2)
    else:
        ax.plot([-c_*r,c_*r],[0,0],'o',color=blue,ms=5.5); r=root(1,y)
        if r==r: ax.plot([0,0],[-c_*y*r,c_*y*r],'s',color=red,ms=5)
    ax.plot(0,0,'k.',ms=6);ax.set_xlim(-.86,.86);ax.set_ylim(-.72,.72);ax.set_aspect('equal');ax.axis('off');ax.set_title(f'y = {y:g}\n{t}',fontsize=8)
ax=fig.add_subplot(gs[1,:])
ax.plot(ys,Mx,color=blue,lw=2);ax.plot(np.r_[y0,ys[ok]],np.r_[0,Sh[ok]],'--',color=red,lw=2)
ax.plot(1,root(0,1.),'o',color='#555',ms=8,clip_on=False,zorder=5)
ax.text(.985,.93,'stationary circle',color='#333');ax.text(.55,.80,'pair on the middle axis',color=blue);ax.text(.975,.42,'pair on the short axis',color=red)
ax.annotate('absorbed at the centre',(y0,.005),xytext=(.66,.17),arrowprops=dict(arrowstyle='-',lw=.7))
ax.set_xlim(1.0,.3125);ax.set_ylim(0,1.05);ax.set_xlabel('short semi-axis y (middle semi-axis = 1, long semi-axis = 3)');ax.set_ylabel('distance from the centre (surface = 1)',fontsize=8);ax.grid(alpha=.25)
fig.savefig('p3en_fig3_split.pdf',bbox_inches='tight');plt.close(fig)

# figure 4

th_,wt=np.polynomial.legendre.leggauss(300); th_=(th_+1)*np.pi/2; wt=wt*np.pi/2; phh=2*np.pi*(np.arange(300)+.5)/300
TH,PH=np.meshgrid(th_,phh,indexing='ij'); WP=(wt[:,None]*np.sin(TH)/2/300).ravel()
cc=np.cos(TH).ravel(); s1=(np.sin(TH)*np.cos(PH)).ravel(); s2=(np.sin(TH)*np.sin(PH)).ravel()
def Tx(y,z):
    P=np.stack([cc,s1,s2],1); l=np.array([1,y,z]); v=P-np.array([1,0,0]); Lv=v*l; Dd=np.sqrt((Lv**2).sum(1)); S_=np.sqrt(((P/l)**2).sum(1)); k=1-P[:,0]
    g=np.minimum(k/(Dd*S_),1-1e-15); a=np.arccos(g); G=2*a*g/np.sqrt(1-g*g)
    return (WP*(P[:,0]*(G-a*a)-k*G*Lv[:,0]/Dd**2)).sum()
lo,hi=2.24,2.40
yy=np.linspace(.3125,1,140); D2f=np.array([brentq(lambda z:Tx(y,z),1.2,4) for y in yy])
zz=np.linspace(lo,hi,40); z1y=np.array([brentq(lambda y:grad(np.array([0,1e-3,0]),np.array([1,y,z]))[1],.5,.8) for z in zz])
print(D2f.max(), yy[D2f.argmax()], D2f[0], np.interp(2.31,zz,z1y))
Yg=np.linspace(.3125,1,700); Zg=np.linspace(lo,hi,400); YY,ZZ=np.meshgrid(Yg,Zg); N=1+2*(ZZ>np.interp(YY,yy,D2f))+2*(YY>np.interp(ZZ,zz,z1y))
from matplotlib.colors import ListedColormap,BoundaryNorm
fig,ax=plt.subplots(figsize=(5.6,2.9))
ax.pcolormesh(Yg,Zg,N,cmap=ListedColormap(['#EEF3F8','#9DBEDD','#3F76AC']),norm=BoundaryNorm([0,2,4,6],3),rasterized=True,shading='nearest')
ax.plot(yy,D2f,'--',color='k',lw=1.2); ax.plot(z1y,zz,'-',color='k',lw=1.2); ax.axhline(2.31,color='#B5471F',lw=1.4)
for y,n,dx,dy in((.9,5,0,7),(.63,3,10,8),(.5,1,0,-15),(.32,3,-8,7)):
    ax.plot([y],[2.31],'o',ms=5,color='#B5471F',mec='white',mew=.7,zorder=5,clip_on=False)
    ax.annotate(f'{n}',(y,2.31),xytext=(dx,dy),textcoords='offset points',ha='center',fontsize=10,fontweight='bold',color='white' if n==5 else 'k')
ax.text(.635,2.385,'$Z_1$',fontsize=9); ax.text(.785,2.246,r'$\partial_2$',fontsize=9,color='white')
for x_,y_,t_,c_,f_ in((.45,2.36,'middle-axis pair only','k',8),(.84,2.36,'both pairs','white',8),(.50,2.265,'centre only','k',8),(.677,2.247,'short-axis\npair only','k',7)): ax.text(x_,y_,t_,fontsize=f_,color=c_,ha='center')
ax.set_xlim(1.0,.3125); ax.set_ylim(lo,hi); ax.set_xlabel('short semi-axis y (decreasing to the right)'); ax.set_ylabel('long semi-axis z')
# Shows: The pair that comes back: enlarged map of shapes, short semi-axis across, long semi-axis up. Along z=2.31 the number of stationary points is 5, 3, 1, 3.
# Methods:
# 1. The derivative at the end of the middle axis and the curvature at the centre along the short axis were computed by floating-point quadrature on the sphere
# 2. The two curves are where these vanish
# 3. Regions are coloured by the number of stationary points, read from the side of each curve
fig.savefig('p3en_fig4_return.pdf',bbox_inches='tight');plt.close(fig)
