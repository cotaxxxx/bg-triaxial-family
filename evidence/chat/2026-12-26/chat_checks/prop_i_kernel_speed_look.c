// speed look only: double, no guarantee. same integrand as (1), three components, inner+outer angular charts
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#define Q 18
#define T 24
static double gx[Q],gw[Q],as[T];
static void gl(){for(int i=0;i<Q;i++){double x=cos(M_PI*(i+.75)/(Q+.5)),d=1;for(int k=0;k<100;k++){double a=1,b=x;for(int m=2;m<=Q;m++){double c=((2*m-1)*x*b-(m-1)*a)/m;a=b;b=c;}d=Q*(x*b-a)/(x*x-1);x-=b/d;}gx[i]=x;gw[i]=2/((1-x*x)*d*d);}
 double c=1;for(int n=0;n<T;n++){as[n]=c/(2*n+1);c*=(2*n+1.)/(2*n+2);}}
static long nodes;
static void val(double s,double t,double r,double de,const double*e,int nu,int nf,double*out){
 double L[3]={1,s,s*t},f1[3]={0},f2[3];int m=0;for(int i=1;i<3;i++)if(fabs(e[i])<fabs(e[m]))m=i;double c=0;
 for(int i=0;i<3;i++)f1[i]=-e[m]*e[i];f1[m]+=1;for(int i=0;i<3;i++)c+=f1[i]*f1[i];c=sqrt(c);for(int i=0;i<3;i++)f1[i]/=c;
 f2[0]=e[1]*f1[2]-e[2]*f1[1];f2[1]=e[2]*f1[0]-e[0]*f1[2];f2[2]=e[0]*f1[1]-e[1]*f1[0];
 int M=nf*Q;double*d0=aligned_alloc(64,M*32+256),*d1=aligned_alloc(64,M*32+256),*d2=aligned_alloc(64,M*32+256),*wf=aligned_alloc(64,M*32+256);
 for(int p=0;p<nf;p++)for(int i=0;i<Q;i++){double h=M_PI/nf,f=h*(2*p+1)+h*gx[i],co=cos(f),sn=sin(f);int k=p*Q+i;d0[k]=co*f1[0]+sn*f2[0];d1[k]=co*f1[1]+sn*f2[1];d2[k]=co*f1[2]+sn*f2[2];wf[k]=h*gw[i];}
 double A0=0,A1=0,A2=0;
 for(int ch=0;ch<2;ch++){double lo=0,hi=M_PI;if(!ch)hi=asinh(2*sqrt(r)*sin(M_PI/6)/de);else lo=M_PI/3;
 for(int p=0;p<nu;p++){double h=(hi-lo)/nu/2,mm=lo+h*(2*p+1);for(int i=0;i<Q;i++){double u=mm+h*gx[i],x,y,a,b,k,W,hh;
  if(!ch){double sg=de*sinh(u)/sqrt(r);hh=de*cosh(u);double rh=sqrt(1-sg*sg/4);x=1-sg*sg/2;y=sg*rh;a=(de-sg*sg/2)/hh;b=y/hh;k=(de+r*sg*sg/2)/hh;W=sg*hh/sqrt(r)/(4*M_PI);}
  else{x=cos(u);y=sin(u);double z=2*sin(u/2)*sin(u/2);k=de+r*z;hh=sqrt(de*de+2*r*z);a=(x-r)/hh;b=y/hh;k/=hh;W=y/(4*M_PI);}
  double s0=0,s1=0,s2=0;
  #pragma omp simd reduction(+:s0,s1,s2)
  for(int f=0;f<M;f++){
   double X0=x*e[0]+y*d0[f],X1=x*e[1]+y*d1[f],X2=x*e[2]+y*d2[f];
   double Z0=L[0]*(a*e[0]+b*d0[f]),Z1=L[1]*(a*e[1]+b*d1[f]),Z2=L[2]*(a*e[2]+b*d2[f]);
   double n1=X1/L[1],n2=X2/L[2],D=Z0*Z0+Z1*Z1+Z2*Z2,S=X0*X0+n1*n1+n2*n2,g=k/sqrt(D*S);g=g>1?1:g;
   double ag=fabs(g),big=ag>.5,z=big?(1-ag)*.5:g*g,rz=big?sqrt(z):ag,P=as[T-1];
   for(int n=T-2;n>=0;n--)P=P*z+as[n];
   double q=P*rz,ac=big?2*q:M_PI_2-q;ac=g<0?M_PI-ac:ac;          // acos g
   double w=(1-g)*(1+g),P0=(g>.5)?2*P/sqrt((1+g)*.5):2*ac/sqrt(w);
   double G=g*P0,Ph=G-ac*ac,H=k*G/D,ww=wf[f];
   s0+=ww*(X0*Ph-H*L[0]*Z0);s1+=ww*(X1*Ph-H*L[1]*Z1);s2+=ww*(X2*Ph-H*L[2]*Z2);}
  A0+=h*gw[i]*W*s0;A1+=h*gw[i]*W*s1;A2+=h*gw[i]*W*s2;nodes+=M;}}}
 out[0]=A0/(r*e[0]);out[1]=A1/(r*e[1]);out[2]=A2/(r*e[2]);free(d0);free(d1);free(d2);free(wf);}
int main(){gl();double e[4][3]={{.5,.5,sqrt(.5)},{.2,.1,0},{.7,.7,0},{.05,.6,0}};
 for(int c=0;c<4;c++){double n=e[c][0]*e[c][0]+e[c][1]*e[c][1];e[c][2]=sqrt(1-n);
  double de[4]={.25,1./64,1e-3,1e-5};double o[3],ref[3];val(3.2,6,1-de[c],de[c],e[c],64,96,ref);
  for(int k=0;k<4;k++){int nu=(int[]){8,8,12,16}[k],nf=(int[]){16,32,32,48}[k];nodes=0;clock_t t=clock();int R=20;for(int z=0;z<R;z++)val(3.2,6,1-de[c],de[c],e[c],nu,nf,o);
   double dt=(double)(clock()-t)/CLOCKS_PER_SEC;printf("1-r=%g tau%d phi%d W3=%.12f err %.1e nodes %ld  %.2f ms/pt %.1f ns/node\n",de[c],nu,nf,o[2],fabs(o[2]-ref[2]),nodes/R,1e3*dt/R,1e9*dt/nodes);}}}
