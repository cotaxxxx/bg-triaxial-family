#pragma once
#include <mpfr.h>
#include <gmpxx.h>
#include <algorithm>
#include <stdexcept>
#include <string>
#include <ostream>

using Q = mpq_class;
static constexpr mpfr_rnd_t down = MPFR_RNDD, up = MPFR_RNDU;
struct Real {
    mpfr_t x;
    mp_limb_t limbs[(128+GMP_NUMB_BITS-1)/GMP_NUMB_BITS]{};
    Real() { mpfr_custom_init_set(x,MPFR_ZERO_KIND,0,128,limbs); }
    Real(const Real& z) : Real() { mpfr_set(x,z.x,MPFR_RNDN); }
    Real& operator=(const Real& z) { mpfr_set(x,z.x,MPFR_RNDN); return *this; }
    ~Real() = default;
};
inline bool operator<(const Real& a,const Real& b) {return mpfr_less_p(a.x,b.x);}
inline Q exact(const Real& a) {
    if (!mpfr_number_p(a.x)) throw std::runtime_error("nonfinite endpoint");
    if (mpfr_zero_p(a.x)) return Q(0);
    mpz_class z;
    long e=mpfr_get_z_2exp(z.get_mpz_t(),a.x);
    Q q(z); if(e>=0) q<<=e; else q>>=-e;
    return q;
}
struct I {
    Real l,h;
    I()=default;
    I(long n) { mpfr_set_si(l.x,n,down); mpfr_set_si(h.x,n,up); }
    explicit I(const Q& a):I(a,a) {}
    I(const Q& a,const Q& b) {
        if(b<a) throw std::runtime_error("invalid rational interval");
        Q left=a, right=b; left.canonicalize(); right.canonicalize();
        mpfr_set_q(l.x,left.get_mpq_t(),down); mpfr_set_q(h.x,right.get_mpq_t(),up);
    }
    I(Real a,Real b):l(a),h(b) {
        if(b<a) throw std::domain_error("empty intersection");
    }
};
inline I operator+(const I&a,const I&b){ I z;mpfr_add(z.l.x,a.l.x,b.l.x,down);mpfr_add(z.h.x,a.h.x,b.h.x,up);return z; }
inline I operator-(const I&a){ I z;mpfr_neg(z.l.x,a.h.x,down);mpfr_neg(z.h.x,a.l.x,up);return z; }
inline I operator-(const I&a,const I&b){return a+(-b);}
inline I operator*(const I&a,const I&b){
    I z;
    if ((mpfr_zero_p(a.l.x) && mpfr_zero_p(a.h.x)) || (mpfr_zero_p(b.l.x) && mpfr_zero_p(b.h.x))) return z;
    if(mpfr_sgn(a.l.x)>=0 && mpfr_sgn(b.l.x)>=0){
        mpfr_mul(z.l.x,a.l.x,b.l.x,down);mpfr_mul(z.h.x,a.h.x,b.h.x,up);return z;
    }
    if(mpfr_sgn(a.h.x)<=0) return ((mpfr_sgn(b.h.x)<=0)? (-a)*(-b): -((-a)*b));
    if(mpfr_sgn(b.h.x)<=0) return -(a*(-b));
    if(mpfr_sgn(b.l.x)>=0) {
        mpfr_mul(z.l.x,a.l.x,b.h.x,down);mpfr_mul(z.h.x,a.h.x,b.h.x,up);return z;
    }
    if(mpfr_sgn(a.l.x)>=0) return b*a;
    Real tmp;
    mpfr_mul(z.l.x,a.l.x,b.h.x,down);mpfr_mul(tmp.x,a.h.x,b.l.x,down);mpfr_min(z.l.x,z.l.x,tmp.x,down);
    mpfr_mul(z.h.x,a.l.x,b.l.x,up);mpfr_mul(tmp.x,a.h.x,b.h.x,up);mpfr_max(z.h.x,z.h.x,tmp.x,up);return z;
}
inline I operator/(const I&a,const I&b){
    if(mpfr_sgn(b.l.x)<=0) throw std::runtime_error("division without positive lower bound");
    I inv;mpfr_ui_div(inv.l.x,1,b.h.x,down);mpfr_ui_div(inv.h.x,1,b.l.x,up);return a*inv;
}
inline I sq(const I&a){
    I z;Real x;
    mpfr_sqr(z.h.x,a.l.x,up);mpfr_sqr(x.x,a.h.x,up);mpfr_max(z.h.x,z.h.x,x.x,up);
    if(mpfr_sgn(a.l.x)>0)mpfr_sqr(z.l.x,a.l.x,down);
    else if(mpfr_sgn(a.h.x)<0)mpfr_sqr(z.l.x,a.h.x,down);
    return z;
}
inline I sqrtI(const I&a){
    if(mpfr_sgn(a.l.x)<0)throw std::runtime_error("negative sqrt");
    I z;mpfr_sqrt(z.l.x,a.l.x,down);mpfr_sqrt(z.h.x,a.h.x,up);return z;
}
inline I logI(const I&a){
    if(mpfr_sgn(a.l.x)<=0)throw std::runtime_error("nonpositive log");
    I z;mpfr_log(z.l.x,a.l.x,down);mpfr_log(z.h.x,a.h.x,up);return z;
}
inline I piI(){I z;mpfr_const_pi(z.l.x,down);mpfr_const_pi(z.h.x,up);return z;}
inline I meet(const I&a,const I&b){
    if(a.h<b.l || b.h<a.l) throw std::domain_error("empty intersection ["+exact(a.l).get_str()+","+exact(a.h).get_str()+"] and ["+exact(b.l).get_str()+","+exact(b.h).get_str()+"]");
    return I(std::max(a.l,b.l),std::min(a.h,b.h));
}
inline I floor_at(const I&a,const Real&b){return I(std::max(a.l,b),a.h);}
inline I sym(const I&a){ Q left=-exact(a.l), right=exact(a.h); Q width=std::max(left,right); return I(-width,width); }
inline std::ostream& operator<<(std::ostream&o,const I& a){return o<<"[\""<<exact(a.l)<<"\",\""<<exact(a.h)<<"\"]";}
