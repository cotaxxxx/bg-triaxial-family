#include <math.h>
#include <time.h>
#include <immintrin.h>
#define V8 __attribute__((vector_size(64)))
typedef double v8 V8;
static const double cP[19]={0x1.358e1a79ed7e0p+1,0x1.0ded320818c95p-1,0x1.1da08d34f3660p-3,0x1.45030651620efp-5,0x1.8025d0be07627p-7,0x1.d0c3377ad6013p-9,0x1.1d9e545c3232ep-10,0x1.631179cf1f426p-12,0x1.bd36a473e9accp-14,0x1.1904c71d18215p-15,0x1.64aabefb55565p-17,0x1.c60c752336e11p-19,0x1.2257331c70252p-20,0x1.7c5c1dbff018fp-22,0x1.ebb8223eba92fp-24,0x1.04d71e3f7517fp-25,0x1.47c7c2fe92364p-27,0x1.b5819ee025627p-28,0x1.241671b854ccep-29},cF[19]={0x1.18bc4418cafe2p+0,0x1.358e1a79ed7f3p+0,0x1.0ded320818bbap-3,0x1.7cd6119bde156p-6,0x1.450306518fd40p-8,0x1.335173de0c8dep-10,0x1.35d77a34858abp-12,0x1.466bc4b680348p-14,0x1.6311833fc53a3p-16,0x1.8bc157b3d95c1p-18,0x1.c19f8a3e18706p-20,0x1.0330fdff64e47p-21,0x1.2eca1c6507148p-23,0x1.6a55838f9a51fp-25,0x1.b144427b1250ep-27,0x1.c37a881918365p-29,0x1.0af165569ee35p-30,0x1.2c4b1c26c98f1p-31,0x1.7a0b9d0fd6ee0p-33};
// rows: x,y,a,b,p,W ; cs: per N_phi cos/sin
double ev(int nr,const double*row,const int*Nf,const double*const*cs,const double*L,const double*e0,const double*m,const double*n,double*E){
 double E0=0,E1=0,E2=0;long nodes=0;
 for(int i=0;i<nr;i++){const double*R=row+6*i;double x=R[0],y=R[1],a=R[2],b=R[3],p=R[4];int M=Nf[i];const double*c=cs[i],*s=c+M;v8 S0={0},S1={0},S2={0};
  double V0a=a*L[0]*e0[0],V1a=a*L[1]*e0[1],V2a=a*L[2]*e0[2],N0a=x*e0[0]/L[0],N1a=x*e0[1]/L[1],N2a=x*e0[2]/L[2];
  for(int k=0;k<M;k+=8){v8 co,sn;__builtin_memcpy(&co,c+k,64);__builtin_memcpy(&sn,s+k,64);
   v8 w0=co*m[0]+sn*n[0],w1=co*m[1]+sn*n[1],w2=co*m[2]+sn*n[2];
   v8 V0=V0a+(b*L[0])*w0,V1=V1a+(b*L[1])*w1,V2=V2a+(b*L[2])*w2,N0=N0a+(y/L[0])*w0,N1=N1a+(y/L[1])*w1,N2=N2a+(y/L[2])*w2;
   v8 vv=V0*V0+V1*V1+V2*V2,nn=N0*N0+N1*N1+N2*N2,z=1.0/(vv*nn),g=p*(v8)__builtin_ia32_sqrtpd512_mask((__m512d)z,(__m512d)z,-1,4);
   g=(v8)_mm512_min_pd((__m512d)g,_mm512_set1_pd(1.0));v8 Y=1.0-2.0*g,P=Y*0+cP[18],F=Y*0+cF[18];for(int d=17;d>=0;d--){P=P*Y+cP[d];F=F*Y+cF[d];}
   v8 G=g*P,Ph=G-F,cc=p*G*(nn*z);S0+=N0*Ph-cc*V0;S1+=N1*Ph-cc*V1;S2+=N2*Ph-cc*V2;}
  double q=R[5]/M,t0=0,t1=0,t2=0;for(int k=0;k<8;k++){t0+=S0[k];t1+=S1[k];t2+=S2[k];}E0+=q*t0;E1+=q*t1;E2+=q*t2;nodes+=M;}
 E[0]=L[0]*E0;E[1]=L[1]*E1;E[2]=L[2]*E2;return nodes;}
double bench(int rep,int nr,const double*row,const int*Nf,const double*const*cs,const double*L,const double*e0,const double*m,const double*n,double*E){struct timespec A,B;double nd=0;clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&A);for(int i=0;i<rep;i++)nd+=ev(nr,row,Nf,cs,L,e0,m,n,E);clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&B);return ((B.tv_sec-A.tv_sec)*1e9+B.tv_nsec-A.tv_nsec)/nd;}
