#pragma once
#include "interval.hpp"
#include <array>
#include <map>
#include <vector>
#include <cmath>
#include <chrono>
#include <ctime>
#include <tuple>

inline I top(const I& x) {return I(x.h,x.h);}
inline I bottom(const I& x) {return I(x.l,x.l);}
inline I absmax(const I& x) {return top(I(std::max((-x).h,x.h),std::max((-x).h,x.h)));}
inline I symmetric(const I& u) {return I((-u).l,u.h);}
inline bool positive(const I& x) {return mpfr_sgn(x.l.x)>0;}
inline bool strict_sign(const I& x) {return positive(x)||mpfr_sgn(x.h.x)<0;}
inline I width(const I& x) {return top(x)-bottom(x);}
inline const I PI=piI();
inline I dyadic(int n,int d) {I a(n);mpfr_div_2ui(a.l.x,a.l.x,d,down);mpfr_div_2ui(a.h.x,a.h.x,d,up);return a;}
struct Range {int j=0,d=0; I mid() const{return dyadic(2*j+1,d+1);}
    I half() const{return dyadic(1,d+1);} Range child(int k) const{return {2*j+k,d+1};}};
struct Panel {Range theta,phi;};
inline I trig(const I& u,bool cosine) {
    auto fn=cosine?mpfr_cospi:mpfr_sinpi;
    I out;Real v;
    fn(out.l.x,u.l.x,down);fn(v.x,u.h.x,down);mpfr_min(out.l.x,out.l.x,v.x,down);
    fn(out.h.x,u.l.x,up);fn(v.x,u.h.x,up);mpfr_max(out.h.x,out.h.x,v.x,up);
    I twice=u*2;
    long first=mpfr_get_si(twice.l.x,MPFR_RNDU),last=mpfr_get_si(twice.h.x,MPFR_RNDD);
    for(long k=first;k<=last;k++){
        long t=((k+(cosine?1:0))%4+4)%4;
        if(t==1)mpfr_set_ui(out.h.x,1,up);
        if(t==3)mpfr_set_si(out.l.x,-1,down);
    }
    return out;
}
// Complex rectangle with symmetric imaginary radius b.
struct Z {
    I re,b;
    Z():re(0),b(0){} Z(const I& x):re(x),b(0){} Z(const I& x,const I& y):re(x),b(top(y)){}
};
inline Z operator+(const Z& a,const Z& b) {return {a.re+b.re,a.b+b.b};}
inline Z operator-(const Z& a,const Z& b) {return {a.re-b.re,a.b+b.b};}
inline Z operator*(const Z& a,const Z& b) {
    return {a.re*b.re+symmetric(a.b*b.b),absmax(a.re)*b.b+absmax(b.re)*a.b};
}
inline Z square(const Z& a) {return {sq(a.re)-I(Real(),sq(a.b).h),2*absmax(a.re)*a.b};}
inline I mag(const Z& a) {return top(sqrtI(sq(absmax(a.re))+sq(a.b)));}
inline Z invroot(const Z& a) {
    I low=bottom(a.re),root=sqrtI(low),inv=1/root;
    return {I((root/mag(a)).l,inv.h),a.b*inv/(2*low)};
}
inline Z complex_trig(const I& real,const I& imag,bool cosine){
    I cs=trig(real,cosine),ss=trig(real,!cosine);
    I ch,sh; mpfr_cosh(ch.h.x,imag.h.x,up);mpfr_set_ui(ch.l.x,1,down);
    mpfr_sinh(sh.h.x,imag.h.x,up);
    return {cs*ch,absmax(ss)*sh};
}
template<class T> T weighted(const I& a,const I& b,const T& c2,const T& s2){
    return mpfr_cmp(a.h.x,b.l.x)<=0 ? T(a)+T(b-a)*s2 : T(b)+T(a-b)*c2;
}
struct Shape {
    I aa,bb,cc,ia,ib,ic,r;
    bool center,endpoint;
    int cap;
    Shape(int axis,int corner,int zone):r(zone==0?I(0):zone==1?dyadic(3,3):I(1)),
        center(zone==0),endpoint(zone==2),cap(center?32768:endpoint?2048:4096) {
        I s(corner?Q(16,5):Q(2)),t(corner?6:2);
        std::array<I,3> axes={I(1),sq(s),sq(s*t)};
        aa=axes[axis];bb=axes[(axis+1)%3];cc=axes[(axis+2)%3];ia=1/aa;ib=1/bb;ic=1/cc;
    }
};
struct Ang {Z c,s,ch,sh;};
inline const Ang& angle(const Range& a,bool phi,bool extend,bool half_needed,int part) {
    using Key=std::tuple<int,int,bool,bool,bool,int>;
    static std::map<Key,Ang> cache;
    Key key={a.j,a.d,phi,extend,half_needed,part};
    auto it=cache.find(key); if(it!=cache.end())return it->second;
    I scale=phi?dyadic(1,1):I(1),m=a.mid()*scale,h=a.half()*scale;
    I rh=(extend?dyadic(5,2):I(1))*h;
    I real=part==0?m+symmetric(rh):m+rh*I(Q(part<0?-1:0),Q(part<0?0:1));
    I imag=extend?PI*I(Q(3,4))*h:I(0);
    auto at=[&](bool cos,bool half){I f=half?dyadic(1,1):I(1);
        return extend?complex_trig(real*f,imag*f,cos):Z(trig(real*f,cos));};
    return cache.emplace(key,Ang{at(true,false),at(false,false),half_needed?at(true,true):Z(),half_needed?at(false,true):Z()}).first->second;
}
// Returns the upper modulus bound, or zero if this direction needs a split.
inline I certify(const Shape& a,const Panel& p,int dir,int ti,int vi) {
    const Ang& u=angle(p.theta,false,dir==0,a.endpoint,ti);
    const Ang& v=angle(p.phi,true,dir==1,false,vi);
    Z B=weighted(a.bb,a.cc,square(v.c),square(v.s));
    Z Bn=weighted(a.ib,a.ic,square(v.c),square(v.s));
    Z N=square(u.c)*Z(a.ia)+square(u.s)*Bn;
    Z D=a.endpoint?square(u.sh)*Z(a.aa)+square(u.ch)*B:square(u.c-Z(a.r))*Z(a.aa)+square(u.s)*B;
    if(!positive(N.re)||!positive(D.re))return I(0);
    Z U=invroot(D)*invroot(N);
    Z k=Z(I(1))-Z(a.r)*u.c;
    Z gamma=(a.endpoint?u.sh:k)*U;
    if(mpfr_cmp_d(mag(Z(I(1))-gamma).h.x,1.5)>0)return I(0);
    I au=mag(U),ag=mag(gamma),ac=mag(u.c),ad=1/bottom(D.re),M;
    if(a.endpoint){
        I w=2*mag(u.sh),vel=a.aa*ad/2,b1=ac*au+w*ag*vel;
        M=PI*mag(u.ch)*(w*ac*5/2+sq(w)*5*b1/4);
    }else{
        I vel=a.aa*mag(Z(a.r)-u.c)*ad,g1=ac*au+ag*vel,weight=PI*mag(u.s)/2;
        if(a.center){
            I g2=2*ac*au*vel+ag*(3*sq(vel)+a.aa*ad);
            M=weight*(2*ac*5*g1+mag(k)*(6*sq(g1)+5*g2));
        }else M=weight*(ac*5+mag(k)*5*g1)/a.r;
    }
    if(mpfr_cmp_ui(M.h.x,a.cap)>0)return I(0);
    return top(M);
}
