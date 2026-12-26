
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 16
static double gx[N],gw[N];
static void gl(){for(int i=0;i<N;i++){double x=cos(M_PI*(i+.75)/(N+.5)),d;for(int k=0;k<100;k++){double a=1,b=x;for(int m=2;m<=N;m++){double c=((2*m-1)*x*b-(m-1)*a)/m;a=b;b=c;}d=N*(x*b-a)/(x*x-1);double e=b/d;x-=e;if(fabs(e)<1e-16)break;}gx[i]=x;gw[i]=2/((1-x*x)*d*d);}}
static double P0(double g){double e=1-g;if(e<1e-4)return 2+2*e/3+4*e*e/15;return 2*acos(g)/sqrt(1-g*g);}
/* own formulas: T=<k G(g) M>; phi by the periodic trapezoid rule */
static double val(int j,double s,double t,double r,double b){
 double K=s*t,cb=cos(b),sb=sin(b),de=1-r;int M=(int)(30*K)+60;double tot=0;
 int charts=(j==2||j==4)?2:1;
 for(int ch=0;ch<charts;ch++){double lo=0,hi=M_PI;if(j==3)hi=M_PI/2;if(charts==2){if(ch==0)hi=asinh(sqrt(r)/de);else lo=M_PI/3;}
  int np=charts==2?10:16;for(int p=0;p<np;p++){double h=(hi-lo)/np/2,m=lo+h*(2*p+1);for(int i=0;i<N;i++){double u=m+h*gx[i],x,y,a,c,q,W;
   if(j==3){x=cos(2*u);y=sin(2*u);a=-sin(u);c=cos(u);q=sin(u);W=4*pow(sin(u),3)*cos(u)/M_PI;}
   else if(charts==2&&ch==0){double sg=de*sinh(u)/sqrt(r),hh=de*cosh(u),rh=sqrt(1-sg*sg/4);x=1-sg*sg/2;y=sg*rh;a=(de-sg*sg/2)/hh;c=y/hh;double k=de+r*sg*sg/2;q=k/hh;W=k*sg*hh/sqrt(r)/(2*M_PI);}
   else{x=cos(u);y=sin(u);double k=de+r*2*sin(u/2)*sin(u/2),hh=sqrt(de*de+4*r*sin(u/2)*sin(u/2));a=(x-r)/hh;c=y/hh;q=k/hh;W=k*y/(2*M_PI);}
   double acc=0;for(int f=0;f<=M;f++){double w=(f==0||f==M)?.5:1,co=cos(M_PI*f/M),sn=sin(M_PI*f/M);
    double X=cb*a-sb*c*co,Y=s*(sb*a+cb*c*co),Z=K*c*sn,P=cb*x-sb*y*co,Q=(sb*x+cb*y*co)/s,R=y*sn/K;
    double D=X*X+Y*Y+Z*Z,S=P*P+Q*Q+R*R,g=q/sqrt(D*S);if(g>1)g=1;acc+=w*g*P0(g)*(X*Y/D-P*Q/S);}
   tot+=h*gw[i]*W*acc*M_PI/M;}}}
 return 2*tot/(r*r*sin(2*b));}
int main(int n,char**v){gl();FILE*f=fopen(v[1],"rb"),*o=fopen(v[2],"wb");int id=atoi(v[3]),of=atoi(v[4]);double x[5];long c=0;while(fread(x,8,5,f)==5){if(c++%of==id){double y[2]={(double)(c-1),val((int)x[0],x[1],x[2],x[3],x[4])};fwrite(y,8,2,o);}}return 0;}
