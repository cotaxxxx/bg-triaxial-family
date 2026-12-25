/* float audit model: F=e''''(x) on the axis from the sphere mean of K f(gamma); nodes from stdin: p q x */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#define ND 160
#define NP 48
static double gx[ND],gw[ND];
static void gl(){for(int i=0;i<ND;i++){double z=cos(M_PI*(i+.75)/(ND+.5)),pp;for(int it=0;it<100;it++){double a=1,b=0;for(int j=0;j<ND;j++){double c=b;b=a;a=((2*j+1)*z*b-j*c)/(j+1);}pp=ND*(z*a-b)/(z*z-1);double dz=a/pp;z-=dz;if(fabs(dz)<1e-15)break;}gx[i]=z;gw[i]=1/((1-z*z)*pp*pp);}}
static inline void fder(double y,double*f){ /* derivatives 1..4 of arccos^2 */
  if(1-y<2e-2){double e=1-y; /* series: arccos^2 y = sum_{n>=1} 2^{n}... in e */
    /* arccos(1-e)^2 = sum_{n>=1} (2e)^n * 2*(n!)^2/( (2n)! ) *(1/n^2)/... ; use arcsin^2 series: theta=2 asin(sqrt(e/2)) ; theta^2=4*asin^2(u), asin^2(u)=.5*sum (2u)^{2n}/(n^2 C(2n,n)) */
    double c[16];double C=1;for(int n=1;n<16;n++){C=C*(2.0*n)*(2*n-1)/((double)n*n);c[n]=2*pow(2.0,n)/((double)n*n*C);}
    for(int k=1;k<=4;k++){double s=0;for(int n=15;n>=k;n--){double g=1;for(int m=0;m<k;m++)g*=n-m;s=s*e+0;/*placeholder*/ s+=0; (void)g;}
      s=0;double pw=1;for(int n=k;n<16;n++){double g=1;for(int m=0;m<k;m++)g*=n-m;s+=c[n]*g*pw;pw*=e;}f[k]=(k&1)?-s:s;}
  }else{double w=1-y*y;f[1]=-2*acos(y)/sqrt(w);f[2]=(2+y*f[1])/w;f[3]=(3*y*f[2]+f[1])/w;f[4]=(5*y*f[3]+4*f[2])/w;}
}
int main(){gl();double cp[NP];for(int i=0;i<NP;i++){double c=cos(M_PI/2*(i+.5)/NP);cp[i]=c*c;}
 double p,q,x;while(scanf("%lf %lf %lf",&p,&q,&x)==3){double S=0;
  for(int i=0;i<ND;i++){double d=gx[i],R=1-d*d,s=0;for(int j=0;j<NP;j++){double X=R*cp[j],Y=R*(1-cp[j]);
    double D=(x-d)*(x-d)+p*p*X+q*q*Y,N=d*d+X/p/p+Y/q/q,Mi=1/sqrt(D*N),K=1-d*x,g=K*Mi;if(g>1)g=1;double a=(x-d)/D,h1=-a,h2=-3*a*h1-1/D,h3=-5*a*h2-4*h1/D,h4=-7*a*h3-9*h2/D;
    double g1=g*h1-d*Mi,g2=g*h2-2*d*Mi*h1,g3=g*h3-3*d*Mi*h2,g4=g*h4-4*d*Mi*h3,f[5];fder(g,f);
    double T4=f[1]*g4+f[2]*(4*g1*g3+3*g2*g2)+6*f[3]*g1*g1*g2+f[4]*g1*g1*g1*g1,T3=f[1]*g3+3*f[2]*g1*g2+f[3]*g1*g1*g1;s+=K*T4-4*d*T3;}
   S+=gw[i]*s/NP;}printf("%.12g\n",S);} }
