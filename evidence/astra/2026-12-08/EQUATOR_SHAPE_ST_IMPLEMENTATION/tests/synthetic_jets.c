/* Synthetic algebra only.  No angular panels, solve(), or E1-E4 targets.
 * Build using the same declared MPFR/GMP development dependencies as kernel.
 * The included main is called only with arguments that must be rejected. */
#define main registered_kernel_main
#include "../src/kernel.c"
#undef main
#include <unistd.h>

static void same(I a,I b){assert(cmp(a.lo,b.lo)==0&&cmp(a.hi,b.hi)==0);}
static void overlaps(I a,I b){assert(cmp(a.lo,b.hi)<=0&&cmp(b.lo,a.hi)<=0);}
static void contains_q(I actual,mpq_t lo,mpq_t hi){
 assert(cmp(actual.lo,rational(lo,DOWN))<=0);
 assert(cmp(actual.hi,rational(hi,UP))>=0);
}
static unsigned long small_factorial(unsigned n){
 unsigned long out=1;for(unsigned i=2;i<=n;i++)out*=i;return out;
}

/* Exact c_n recurrence in GMP rationals, unrelated to interval tables. */
static void coefficient(mpq_t out,int n){
 mpq_set_ui(out,2,1);
 mpq_t scale;mpq_init(scale);
 for(int m=1;m<n;m++){
  mpq_set_ui(scale,(unsigned long)m*m,(unsigned long)(m+1)*(2*m+1));
  mpq_mul(out,out,scale);
 }
 mpq_clear(scale);
}
static void endpoint_value(mpq_t out,int derivative,int a,int v){
 int k=derivative+a+v;
 if(k==0){mpq_set_ui(out,0,1);return;}
 coefficient(out,k);
 mpq_t scale;mpq_init(scale);
 mpq_set_si(scale,k%2?-(long)small_factorial(k):(long)small_factorial(k),
            small_factorial(a)*small_factorial(v));
 mpq_canonicalize(scale);
 mpq_mul(out,out,scale);mpq_clear(scale);
}
static void endpoint_series(void){
 layout(2,0,4);
 J g=constant(one);entry(&g,ix(1,0,0),one);entry(&g,ix(0,0,1),one);
 mpq_t exact;mpq_init(exact);
 for(int d=0;d<=2;d++){
  J value=fun_derivative(g,d);
  for(int a=0;a<=2;a++)for(int v=0;v<=4;v++){
   endpoint_value(exact,d,a,v);
   contains_q(at(&value,ix(a,0,v)),exact,exact);
  }
 }
 mpq_clear(exact);
 puts("PASS F, F', F'' jets at gamma=1 through F^(8)");
}

/* Exact finite-series and 5/2 first-omitted-term enclosure at gamma=1/2.
 * Positive terms permit testing the complete interval, including the tail. */
static void half_series_bounds(mpq_t lo,mpq_t hi,int derivative,int a,int v){
 int k=derivative+a+v;
 mpq_t sum,term,c,factor,tail;mpq_inits(sum,term,c,factor,tail,NULL);
 mpq_set_ui(sum,0,1);mpq_set_ui(c,2,1);
 for(int n=1;n<=97;n++){
  if(n>=k){
   mpq_set(term,c);
   for(int j=0;j<k;j++){mpq_set_ui(factor,n-j,1);mpq_mul(term,term,factor);}
   mpq_div_2exp(term,term,(mp_bitcnt_t)(n-k));
   mpq_set_ui(factor,1,small_factorial(a)*small_factorial(v));
   mpq_mul(term,term,factor);
   if(n<=96)mpq_add(sum,sum,term);
   else{mpq_set_ui(factor,5,2);mpq_mul(tail,term,factor);}
  }
  mpq_set_ui(factor,(unsigned long)n*n,(unsigned long)(n+1)*(2*n+1));
  mpq_mul(c,c,factor);
 }
 mpq_set(lo,sum);mpq_add(hi,sum,tail);
 if(k%2){mpq_neg(term,lo);mpq_neg(lo,hi);mpq_set(hi,term);}
 mpq_clears(sum,term,c,factor,tail,NULL);
}
static void nonzero_series_tail(void){
 layout(2,0,4);
 J g=constant(dyadic(.5));entry(&g,ix(1,0,0),one);entry(&g,ix(0,0,1),one);
 mpq_t lo,hi;mpq_inits(lo,hi,NULL);
 for(int d=1;d<=2;d++){
  J value=fun_derivative(g,d);
  for(int a=0;a<=2;a++)for(int v=0;v<=4;v++){
   half_series_bounds(lo,hi,d,a,v);
   contains_q(at(&value,ix(a,0,v)),lo,hi);
  }
 }
 mpq_clears(lo,hi,NULL);
 puts("PASS shifted positive series and rigorous tail at gamma=1/2");
}
static void constant_only_bounds(void){
 layout(2,0,4);
 J original=constant((I){num(-3),num(4)});
 for(int i=1;i<sz;i++)entry(&original,i,(I){num(-100-i),num(200+i)});
 J bounded=jconstant_bound(original,(I){num(-2),num(2)});
 assert(bounded.mask==original.mask);same(bounded.c[0],(I){num(-2),num(2)});
 for(int i=1;i<sz;i++)same(at(&bounded,i),at(&original,i));
 puts("PASS range intersection changes only jet constant term");
}
static J polynomial(long c,long a,long aa){
 J out=constant(integer(c));
 if(a)entry(&out,ix(1,0,0),integer(a));
 if(aa)entry(&out,ix(2,0,0),integer(aa));
 return out;
}
static void group_and_chain_algebra(void){
 for(int direction=0;direction<2;direction++){
  layout(2,2,0);
  J S=constant(integer(2)),T=constant(integer(4));
  if(direction==0)entry(&S,ix(0,1,0),one);else entry(&T,ix(0,1,0),one);
  J xsq[3]={polynomial(1,1,0),polynomial(2,-1,1),polynomial(3,2,0)};
  J ysq[3]={polynomial(2,0,1),polynomial(1,1,0),polynomial(4,-1,0)};
  J ss=jsq(S),ll=jsq(jmul(S,T));
  J d2=jplus(jplus(xsq[0],jmul(ss,xsq[1])),jmul(ll,xsq[2]));
  J b2=jplus(jplus(ysq[0],jdiv(ysq[1],ss)),jdiv(ysq[2],ll));
  J product=jmul(d2,b2),groups[3];
  shape_groups(xsq,ysq,S,T,direction,groups);
  J total=jplus(jplus(groups[0],groups[1]),groups[2]);
  for(int i=0;i<sz;i++)same(at(&product,i),at(&total,i));
  I sigma=integer(direction==0?2:4);
  for(int a=0;a<=2;a++){
   I minus_group=at(&groups[0],ix(a,0,0)),plus_group=at(&groups[2],ix(a,0,0));
   same(times(sigma,at(&product,ix(a,1,0))),times(integer(2),minus(plus_group,minus_group)));
   same(times(times(integer(2),square(sigma)),at(&product,ix(a,2,0))),
        plus(times(integer(2),plus_group),times(integer(6),minus_group)));
  }
  ShapeRatios ratios=shape_ratios(groups,dyadic(1./1024));
  assert(cmp(ratios.A.c[0].lo,num(-2))>=0&&cmp(ratios.A.c[0].hi,num(2))<=0);
  assert(cmp(ratios.B.c[0].lo,num(0))>=0&&cmp(ratios.B.c[0].hi,num(6))<=0);
  assert(cmp(ratios.T.c[0].lo,valueq("-25/12").lo)>=0&&cmp(ratios.T.c[0].hi,num(2))<=0);
  J k=constant(dyadic(.5)),jac=constant(one);
  entry(&k,ix(1,0,0),dyadic(1./16));entry(&jac,ix(1,0,0),dyadic(1./8));
  J gamma=jdiv(k,invroot(product,1));
  J direct=jmul(jmul(jac,k),fun(gamma));
  J analytic=shape_formula(jac,k,direction==0?S:T,ratios);
  for(int a=0;a<=2;a++)overlaps(times(integer(2),at(&direct,ix(a,2,0))),at(&analytic,ix(a,0,0)));
 }
 puts("PASS synthetic monomial grouping, pure shape derivatives, and chain rule");
}
static void reject_contact_cli(void){
 char *args[]={"kernel","1","2","5","2","2","4","4","0","0","0","0","0","0",NULL};
 alarm(2); /* A regression must never accidentally run a long integration. */
 assert(registered_kernel_main(14,args)==2);
 args[1]="2";assert(registered_kernel_main(14,args)==2);
 args[1]="0";args[2]="3";assert(registered_kernel_main(14,args)==2);
 alarm(0);
 assert(integrand_calls==0&&integrand_wall_ns==0&&integrand_cpu_ns==0);
 assert(elapsed_ns((struct timespec){5,900000000},(struct timespec){6,100000000})==UINT64_C(200000000));
 puts("PASS contact/auto/non-H curvature requests rejected before evaluation");
}
int main(void){
 tables();
 endpoint_series();nonzero_series_tail();constant_only_bounds();group_and_chain_algebra();reject_contact_cli();
 puts("SYNTHETIC_ONLY: no angular quadrature and no E1-E4 execution");
 return 0;
}
