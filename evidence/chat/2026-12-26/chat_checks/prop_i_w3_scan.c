
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 16
static double gx[N],gw[N];
static void gl(){for(int i=0;i<N;i++){double x=cos(M_PI*(i+.75)/(N+.5)),d;for(int k=0;k<100;k++){double a=1,b=x;for(int m=2;m<=N;m++){double c=((2*m-1)*x*b-(m-1)*a)/m;a=b;b=c;}d=N*(x*b-a)/(x*x-1);double e=b/d;x-=e;if(fabs(e)<1e-16)break;}gx[i]=x;gw[i]=2/((1-x*x)*d*d);}}
static double P0(double g){double e=1-g;if(e<1e-4)return 2+2*e/3+4*e*e/15;return 2*acos(g)/sqrt(1-g*g);}
/* q=r e, e unit; E_a=<-xi_a F + k P0 L_a (n_a-u_a g)/D>, returns E_a/q_a for a=1,2,3 */
static void val(double s,double t,double r,double*e,double*out){double L[3]={1,s,s*t},f1[3],f2[3],de=1-r;
 int m=0;for(int i=1;i<3;i++)if(fabs(e[i])<fabs(e[m]))m=i;double c=0;for(int i=0;i<3;i++){f1[i]=-e[m]*e[i];}f1[m]+=1;for(int i=0;i<3;i++)c+=f1[i]*f1[i];c=sqrt(c);for(int i=0;i<3;i++)f1[i]/=c;
 f2[0]=e[1]*f1[2]-e[2]*f1[1];f2[1]=e[2]*f1[0]-e[0]*f1[2];f2[2]=e[0]*f1[1]-e[1]*f1[0];
 int M=(int)(30*s*t)+60;double A[3]={0,0,0};int near=r>.75&&r<1,ch2=near?2:1;
 for(int ch=0;ch<ch2;ch++){double lo=0,hi=M_PI;if(r>=1)hi=M_PI/2;if(near){if(!ch)hi=asinh(sqrt(r)/de);else lo=M_PI/3;}int np=10;
 for(int p=0;p<np;p++){double h=(hi-lo)/np/2,mm=lo+h*(2*p+1);for(int i=0;i<N;i++){double u=mm+h*gx[i],x,y,a,b,q,W;
  if(r>=1){x=cos(2*u);y=sin(2*u);a=-sin(u);b=cos(u);q=sin(u);W=2*y/2/(2*M_PI)*2/2*2;W=y*2/(4*M_PI);}
  else if(near&&!ch){double sg=de*sinh(u)/sqrt(r),hh=de*cosh(u),rh=sqrt(1-sg*sg/4);x=1-sg*sg/2;y=sg*rh;a=(de-sg*sg/2)/hh;b=y/hh;q=(de+r*sg*sg/2)/hh;W=sg*hh/sqrt(r)/(4*M_PI);}
  else{x=cos(u);y=sin(u);double k=de+r*2*sin(u/2)*sin(u/2),hh=sqrt(de*de+4*r*sin(u/2)*sin(u/2));a=(x-r)/hh;b=y/hh;q=k/hh;W=y/(4*M_PI);}
  double S3[3]={0,0,0};for(int f=0;f<M;f++){double co=cos(2*M_PI*f/M),sn=sin(2*M_PI*f/M),xi[3],Z[3],n[3],D=0,S=0,g=0;
   for(int j=0;j<3;j++){double d=co*f1[j]+sn*f2[j];xi[j]=x*e[j]+y*d;Z[j]=L[j]*(a*e[j]+b*d);n[j]=xi[j]/L[j];D+=Z[j]*Z[j];S+=n[j]*n[j];}
   D=sqrt(D);S=sqrt(S);for(int j=0;j<3;j++){Z[j]/=D;n[j]/=S;}g=q/(D*S);if(g>1)g=1;double ac=acos(g),p0=P0(g);
   for(int j=0;j<3;j++)S3[j]+=-xi[j]*ac*ac+q/D*p0*L[j]*(n[j]-Z[j]*g);}
  for(int j=0;j<3;j++)A[j]+=h*gw[i]*W*S3[j]*2*M_PI/M;}}}
 for(int j=0;j<3;j++)out[j]=A[j]/(r*e[j]);}
int main(int n,char**v){gl();FILE*f=fopen(v[1],"rb"),*o=fopen(v[2],"wb");int id=atoi(v[3]),of=atoi(v[4]);double x[6];long c=0;while(fread(x,8,6,f)==6){if(c++%of==id){double y[4];y[0]=c-1;val(x[0],x[1],x[2],x+3,y+1);fwrite(y,8,4,o);}}return 0;}
