#include <stddef.h>
#include <stdint.h>
#include <math.h>
#include <fenv.h>
#include <immintrin.h>
#include <float.h>
_Static_assert(DBL_MANT_DIG==53 && DBL_MAX_EXP==1024, "binary64 required");
int environment_ok(void) {
    unsigned m=_mm_getcsr();
    return fegetround()==FE_TONEAREST && !(m & ((3u<<13)|(1u<<15)|(1u<<6)));
}
typedef __m256d d4;
static inline d4 splat(double x){return _mm256_set1_pd(x);}
static inline d4 add(d4 x,d4 y){return _mm256_add_pd(x,y);}
static inline d4 mul(d4 x,d4 y){return _mm256_mul_pd(x,y);}
static inline d4 sub(d4 x,d4 y){return _mm256_sub_pd(x,y);}
static inline d4 divv(d4 x,d4 y){return _mm256_div_pd(x,y);}
static int positive_finite(d4 x,int strict){
    d4 ok=strict?_mm256_cmp_pd(x,splat(0),_CMP_GT_OQ):_mm256_cmp_pd(x,splat(0),_CMP_GE_OQ);
    return _mm256_movemask_pd(_mm256_and_pd(ok,_mm256_cmp_pd(x,splat(DBL_MAX),_CMP_LE_OQ)))==15;
}
/* Fixed two AVX2 packets = eight lanes. No contraction, no reassociation. */
int row(size_t n,const double *trig,const double *basis,const double *angle,
        const double *f,const double *p0,double *out) {
    if(!n||n%8||!environment_ok())return 1;
    d4 acc[3][2];for(int j=0;j<3;j++)for(int l=0;l<2;l++)acc[j][l]=splat(0);
    for(size_t i=0;i<n;i+=8)for(int l=0;l<2;l++){
        d4 co=_mm256_loadu_pd(trig+i+4*l),si=_mm256_loadu_pd(trig+n+i+4*l),V[3],N[3];
        for(int j=0;j<3;j++){
            d4 w=add(mul(co,splat(basis[3+j])),mul(si,splat(basis[6+j])));
            d4 v=add(mul(co,splat(basis[12+j])),mul(si,splat(basis[15+j])));
            V[j]=add(mul(splat(angle[2]),splat(basis[j])),mul(splat(angle[3]),w));
            N[j]=add(mul(splat(angle[0]),splat(basis[9+j])),mul(splat(angle[1]),v));
        }
        d4 D=add(add(mul(V[0],V[0]),mul(V[1],V[1])),mul(V[2],V[2]));
        d4 S=add(add(mul(N[0],N[0]),mul(N[1],N[1])),mul(N[2],N[2]));
        if(!positive_finite(D,1)||!positive_finite(S,1))return 2;
        d4 z=divv(splat(1),mul(D,S)),g=mul(splat(angle[4]),_mm256_sqrt_pd(z));
        if(!positive_finite(g,0))return 3;
        g=_mm256_min_pd(g,splat(1));
        d4 Y=sub(splat(1),mul(splat(2),g)),F=splat(f[18]),P=splat(p0[18]);
        for(int j=17;j>=0;j--){F=add(mul(F,Y),splat(f[j]));P=add(mul(P,Y),splat(p0[j]));}
        d4 G=mul(g,P),Phi=sub(G,F),c=mul(mul(splat(angle[4]),G),mul(S,z));
        for(int j=0;j<3;j++)acc[j][l]=add(acc[j][l],sub(mul(N[j],Phi),mul(c,V[j])));
    }
    for(int j=0;j<3;j++){
        double a[8];_mm256_storeu_pd(a,acc[j][0]);_mm256_storeu_pd(a+4,acc[j][1]);
        out[j]=(((a[0]+a[1])+(a[2]+a[3]))+((a[4]+a[5])+(a[6]+a[7])))/(double)n;
        if(!isfinite(out[j]))return 4;
    }
    return environment_ok()?0:5;
}
