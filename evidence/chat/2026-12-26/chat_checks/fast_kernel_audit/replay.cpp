// DIAGNOSTIC_ONLY. Mechanical port of 1ff8188 angular.py, other.py, kernel.py.
// P table nodes only; no axis, no W3, no I calculation.
#include <flint/flint.h>
#include <flint/arb.h>
#include <flint/acb.h>
#include <array>
#include <vector>
#include <sstream>
#include <string>
#include <stdexcept>
#include <cstring>
#include <ctime>
#include <cstdint>
#include <algorithm>
#include <limits>

namespace p {
constexpr slong prec=128;
void need(bool b,const char* why){if(!b) throw std::runtime_error(why);}
uint64_t clock_ns(){
    timespec t{}; need(clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&t)==0,"clock");
    return uint64_t(t.tv_sec)*1000000000ULL+t.tv_nsec;
}
struct R {
    arb_t a;
    R(){arb_init(a);}
    R(long n):R(){arb_set_si(a,n);}
    R(const R& x):R(){arb_set(a,x.a);}
    R(R&& x) noexcept:R(){arb_swap(a,x.a);}
    R& operator=(const R& x){if(this!=&x)arb_set(a,x.a);return *this;}
    R& operator=(R&& x) noexcept{if(this!=&x)arb_swap(a,x.a);return *this;}
    ~R(){arb_clear(a);}
};
struct Z {
    acb_t a;
    Z(){acb_init(a);}
    Z(const R& x):Z(){arb_set(acb_realref(a),x.a);}
    Z(long x):Z(R(x)){}
    Z(const R& x,const R& y):Z(x){arb_set(acb_imagref(a),y.a);}
    Z(const Z& x):Z(){acb_set(a,x.a);}
    Z(Z&& x) noexcept:Z(){acb_swap(a,x.a);}
    Z& operator=(const Z& x){if(this!=&x)acb_set(a,x.a);return *this;}
    Z& operator=(Z&& x) noexcept{if(this!=&x)acb_swap(a,x.a);return *this;}
    ~Z(){acb_clear(a);}
};
#define BINARY(T,op,name) T operator op(const T& x,const T& y){T z;name(z.a,x.a,y.a,prec);return z;}
BINARY(R,+,arb_add) BINARY(R,-,arb_sub) BINARY(R,*,arb_mul) BINARY(R,/,arb_div)
BINARY(Z,+,acb_add) BINARY(Z,-,acb_sub) BINARY(Z,*,acb_mul) BINARY(Z,/,acb_div)
#undef BINARY
R operator-(const R& x){R z;arb_neg(z.a,x.a);return z;}
Z operator-(const Z& x){Z z;acb_neg(z.a,x.a);return z;}
R& operator+=(R& x,const R& y){arb_add(x.a,x.a,y.a,prec);return x;}
bool lt(const R& x,const R& y){return arb_lt(x.a,y.a);}
bool le(const R& x,const R& y){return arb_le(x.a,y.a);}
bool finite(const R& x){return arb_is_finite(x.a);}
bool finite(const Z& x){return acb_is_finite(x.a);}
bool exact(const R& x){return arb_is_exact(x.a);}
#define UNARY(T,func,name) T func(const T& x){T z;name(z.a,x.a,prec);return z;}
UNARY(R,sin,arb_sin) UNARY(R,cos,arb_cos) UNARY(R,sinh,arb_sinh) UNARY(R,cosh,arb_cosh)
UNARY(R,sqrt,arb_sqrt) UNARY(R,asinh,arb_asinh) UNARY(R,acos,arb_acos)
UNARY(Z,sin,acb_sin) UNARY(Z,cos,acb_cos) UNARY(Z,sinh,acb_sinh) UNARY(Z,cosh,acb_cosh)
UNARY(Z,sqrt,acb_sqrt)
#undef UNARY
R abs(const R& x){R z;arb_abs(z.a,x.a);return z;}
R abs(const Z& x){R z;acb_abs(z.a,x.a,prec);return z;}
R real(const Z& x){R z;arb_set(z.a,acb_realref(x.a));return z;}
R imag(const Z& x){R z;arb_set(z.a,acb_imagref(x.a));return z;}
R max(const R& x,const R& y){R z;arb_max(z.a,x.a,y.a,prec);return z;}
R lower(const R& x){
    R z;arf_t a;arf_init(a);arb_get_lbound_arf(a,x.a,prec);arb_set_arf(z.a,a);arf_clear(a);return z;
}
R upper(const R& x){
    R z;arf_t a;arf_init(a);arb_get_ubound_arf(a,x.a,prec);arb_set_arf(z.a,a);arf_clear(a);return z;
}
R error(const R& x){R z;need(finite(x)&&le(R(0),x),"error bound");arb_add_error(z.a,x.a);return z;}
R rat(long a,long b){return R(a)/R(b);}
R pi(){R z;arb_const_pi(z.a,prec);return z;}
template<class T> T sq(const T& x){return x*x;}
R cube(const R& x){R z;arb_pow_ui(z.a,x.a,3,prec);return z;}
Z cube(const Z& x){Z z;acb_pow_ui(z.a,x.a,3,prec);return z;}
template<class T> using V3=std::array<T,3>;
template<class T> T norm2(const V3<T>& v){return sq(v[0])+sq(v[1])+sq(v[2]);}
template<class T> struct Data {T x,y,a,b,k,w,jac;};
template<class T> struct Pair {V3<T> u,n;};
struct Node {R z,w;};
struct Rect {R l,h,b,t;};
struct Context {
    int j,q;
    bool near,central;
    R s,K,r,beta,co,si,P,factor;
    std::vector<Node> nodes;
    uint64_t cert_ns=0,quad_ns=0;
    std::string trace;
    Context(int jj,bool cc,R ss,R tt,R rr,R bb,std::vector<Node> nn):
        j(jj),q(j==0?24:j==1?20:16),near(j==2||j==4),
        central(near&&cc),s(ss),K(ss*tt),r(rr),beta(bb),P(pi()),nodes(std::move(nn)){
        need(j>=0&&j<=4,"table id");
        need(finite(s)&&finite(tt)&&finite(r)&&finite(beta),"input nonfinite");
        need(le(R(1),s)&&le(s,rat(16,5))&&le(R(1),tt)&&le(tt,R(6)),"shape domain");
        need(lt(R(0),beta)&&lt(beta,P/2),"axis excluded");
        need(lt(R(0),r)&&le(r,R(1)),"radial domain");
        need((j==0&&le(r,rat(1,4)))||
             (j==1&&le(rat(1,4),r)&&le(r,rat(3,4)))||
             (j==2&&le(rat(3,4),r)&&le(r,rat(127,128)))||
             (j==3&&exact(r)&&le(R(1),r)&&le(r,R(1)))||
             (j==4&&exact(r)&&le(rat(255,256),r)&&le(r,rat(255,256))),"table radius");
        need(int(nodes.size())==q,"fixed degree");
        for(const auto& n:nodes)
            need(finite(n.z)&&finite(n.w)&&lt(R(-1),n.z)&&lt(n.z,R(1))&&lt(R(0),n.w),"Gauss node");
        co=central?R(1)/sqrt(R(2)):cos(beta);
        si=central?co:sin(beta);
        factor=central?R(1):sin(2*beta);
        need(lt(R(0),factor),"normalizing factor");
    }
};
// Coordinate kernel with the frozen A/B/F and inner/outer G/F' branches.
template<class T> Data<T> coords(const Context& c,const T& u,bool inner){
    const T r(c.r),P(c.P);
    if(c.near){
        if(inner){
            T sig=(1-r)*sinh(u)/T(sqrt(c.r));
            T h=(1-r)*cosh(u), f=sqrt(1-sq(sig)/4);
            T x=1-sq(sig)/2,y=sig*f;
            T a=((1-r)-sq(sig)/2)/h,b=y/h,k=(1-r)+r*sq(sig)/2;
            return {x,y,a,b,k,k/h,sig*h/T(sqrt(c.r))};
        }
        T x=cos(u),y=sin(u),h=sqrt(1+sq(r)-2*r*x),k=1-r*x;
        return {x,y,(x-r)/h,y/h,k,k/h,y};
    }
    if(c.j==3){
        T x=cos(2*u),y=sin(2*u),s=sin(u),f=cos(u);
        return {x,y,-s,f,s,s,4*cube(s)*f/P};
    }
    T x=cos(u),y=sin(u),k=1-r*x;
    return {x,y,x-r,y,k,k,k*y/(2*P)};
}
// Only this routine is tied to the in-plane rotation. The quadrature and
// certification machinery consumes two three-component vectors.
template<class T> Pair<T> vectors(const Context& c,const Data<T>& d,const T& co,const T& sn){
    T s(c.s),K(c.K),a(c.co),b(c.si);
    if(c.central)
        return {{(d.a-d.b*co)*a,s*(d.a+d.b*co)*a,K*d.b*sn},
                {(d.x-d.y*co)*a,(d.x+d.y*co)*a/s,d.y*sn/K}};
    return {{a*d.a-b*d.b*co,s*(b*d.a+a*d.b*co),K*d.b*sn},
            {a*d.x-b*d.y*co,(b*d.x+a*d.y*co)/s,d.y*sn/K}};
}
// Use the same strict ratio 4|Im|^2 < |Re|^2. An outward lower
// bound of abs must not be squared if negative due to a ball overhang.
static bool LEG=false;
R abslo(const R& x){return LEG?lower(abs(x)):max(R(0),lower(abs(x)));}
R real2lo(const V3<Z>& v){
    R z;
    for(const auto& x:v){R a=abslo(real(x));z+=a*a;}
    return z;
}
bool good(const V3<Z>& v){
    for(const auto& x:v)if(!finite(x))return false;
    R im;
    for(const auto& x:v){R a=upper(abs(imag(x)));im+=a*a;}
    return lt(4*im,real2lo(v));
}
bool sector(const Z& w){
    return finite(w)&&lt(R(0),real(w))&&lt(4*abs(imag(w)),3*real(w));
}
Z arg(const R& m,const R& h,bool ext,int side){
    R a=ext?h*5/4:h, width=side?a/2:a;
    return Z(m+width*side+width*error(R(1)),ext?h*error(R(1))*3/4:R(0));
}
bool panelZ(const Context& c,bool inner,const Z& a,const Z& b,R& out){
    auto d=coords(c,a,inner);    auto p=vectors(c,d,cos(b),sin(b));
    if(!good(p.u)||!good(p.n))return false;
    if(c.near){
        if(!sector(d.w))return false;
        out=upper(abs(d.k*d.jac))*25/18;
    }else{
        if(c.j!=3){
            if(!sector(d.w))return false;
        }else{
            if(!finite(d.w))return false;
            R loss=max(-lower(real(d.w)),R(0))+4*upper(abs(imag(d.w)))/5;
            if(!lt(2*loss,3*sqrt(real2lo(p.u))*sqrt(real2lo(p.n))/4)){
                // Both vector tests imply the squared lengths have positive real part.
                // As in other.py, use the principal acb square roots in the fallback.
                Z g=d.w/(sqrt(norm2(p.u))*sqrt(norm2(p.n)));
                if(!finite(g)||!lt(rat(-1,2),real(g)))return false;
            }
        }
        out=upper(abs(d.jac))*c.P*(c.j==3?2:1)*25/9;
    }
    return finite(out)&&le(R(0),out);
}
bool panel(const Context& c,bool inner,const R& u,const R& du,const R& v,const R& dv,
           int dir,int i,int j,R& out){
    return panelZ(c,inner,arg(u,du,dir==0,i),arg(v,dv,dir==1,j),out);
}

// Sound recheck of the SAME rectangle by finer cells. h: half-widths (real u, real v, imag of the extended one).
struct Rep {long acc=0,bad=0,fixed=0,open=0,maxdepth=0,cells=0,viol=0;};
static Rep RP;
Z box(const R& m,const R& h,const R& im,const R& ih){return Z(m+h*error(R(1)),im+ih*error(R(1)));}
bool fine(const Context& c,bool inner,int dir,R mu,R hu,R mv,R hv,R mi,R hi,int depth,int lim){
    RP.cells++; if(depth>RP.maxdepth)RP.maxdepth=depth;
    R o; Z a=dir==0?box(mu,hu,mi,hi):box(mu,hu,R(0),R(0)), b=dir==1?box(mv,hv,mi,hi):box(mv,hv,R(0),R(0));
    if(panelZ(c,inner,a,b,o))return true;
    if(depth>=lim){ // exact centre point: is the condition itself false there?
        R z0(0); Z ca=dir==0?Z(mu,mi):Z(mu,z0),cb=dir==1?Z(mv,mi):Z(mv,z0);
        auto d=coords(c,ca,inner); auto p=vectors(c,d,cos(cb),sin(cb));
        for(const auto* v:{&p.u,&p.n}){R im,re; for(const auto& x:*v){im+=sq(imag(x));re+=sq(real(x));}
            if(lt(re,4*im)){RP.viol++;break;}}
        return false;}
    int w=depth%3;
    for(int q:{-1,1}){
        bool ok= w==0?fine(c,inner,dir,mu+hu*q/2,hu/2,mv,hv,mi,hi,depth+1,lim):
                 w==1?fine(c,inner,dir,mu,hu,mv+hv*q/2,hv/2,mi,hi,depth+1,lim):
                      fine(c,inner,dir,mu,hu,mv,hv,mi+hi*q/2,hi/2,depth+1,lim);
        if(!ok)return false;
    }
    return true;
}
bool certify(Context& c,bool inner,const R& u,const R& du,const R& v,const R& dv,int dir,R& m){
    if(panel(c,inner,u,du,v,dv,dir,0,0,m)){c.trace+='W';return true;}
    R hi;
    for(int i:{-1,1})for(int j:{-1,1}){
        R z;
        if(!panel(c,inner,u,du,v,dv,dir,i,j,z)){c.trace+='X';return false;}
        hi=max(hi,z);
    }
    m=hi;c.trace+='C';return true;
}
struct Piece {R total,major;uint64_t panels=0;};
Piece integrate(Context& c,bool inner){
    R start(0),end(c.j==3?c.P/2:c.P),tau;
    if(c.near){
        tau=asinh(sqrt(c.r)/(1-c.r));
        if(inner)end=asinh(2*sqrt(c.r)*sin(c.P*rat(1,3)/2)/(1-c.r));
        else start=c.P*rat(1,3);
    }
    Piece res;
    std::vector<Rect> todo;
    for(int i=0;i<8;i++)for(int j=0;j<8;j++)
        todo.push_back({rat(i,8),rat(i+1,8),rat(j,8),rat(j+1,8)});
    while(!todo.empty()){
        Rect x=todo.back();todo.pop_back();
        R a=x.h-x.l,b=x.t-x.b;
        need(exact(a)&&exact(b)&&lt(R(0),a)&&lt(R(0),b),"exact dyadic subdivision");
        R u=start+(end-start)*(x.h+x.l)/2,du=(end-start)*a/2;
        R v=c.P*(x.t+x.b)/2,dv=c.P*b/2;
        if(c.near&&inner){
            need(lt(tau/64,rat(1,10))&&lt(du*3/4,rat(1,2)),"inner analytic band");
            need(le(rat(-1,64),x.l-a/8)&&le(x.h+a/8,rat(65,64)),"inner extension");
        }else if(c.near){
            // Multiply the original exact rational comparisons by 96:
            // 96*(1/3 + (2/3)*l_ext) = 32+64*l_ext.
            need(le(R(31),32+64*(x.l-a/8))&&le(32+64*(x.h+a/8),R(161))&&
                 lt(du*3/4,rat(55,100)),"outer analytic band");
        }
        R m,p;
        uint64_t begin=clock_ns();
        bool M=certify(c,inner,u,du,v,dv,0,m),P=certify(c,inner,u,du,v,dv,1,p);
        c.cert_ns+=clock_ns()-begin;
        if(!M||!P){
            need(lt(rat(1,65536),max(a,b)),"panel depth");
            if(P||(!M&&lt(dv,du))){
                R h=(x.h+x.l)/2;need(exact(h),"dyadic midpoint");
                todo.push_back({x.l,h,x.b,x.t});todo.push_back({h,x.h,x.b,x.t});
            }else{
                R h=(x.t+x.b)/2;need(exact(h),"dyadic midpoint");
                todo.push_back({x.l,x.h,x.b,h});todo.push_back({x.l,x.h,h,x.t});
            }
            continue;
        }
        res.panels++;
        res.major+=4*du*dv*(m+p);
        LEG=false;
        for(int dir:{0,1}){
            RP.acc++;
            R z; bool w=panel(c,inner,u,du,v,dv,dir,0,0,z);
            if(!w){w=true;for(int i:{-1,1})for(int j:{-1,1})if(w&&!panel(c,inner,u,du,v,dv,dir,i,j,z))w=false;}
            if(!w){RP.bad++;
                R hu=dir==0?du*5/4:du,hv=dir==1?dv*5/4:dv,hi=(dir==0?du:dv)*3/4;
                if(fine(c,inner,dir,u,hu,v,hv,R(0),hi,0,24))RP.fixed++;else RP.open++;}
        }
        LEG=true;

    }
    return res;
}
struct Output {R value;uint64_t first,second,cert,quad;std::string trace;};
Output calc(Context& c){
    Piece a=integrate(c,c.near),b;
    if(c.near)b=integrate(c,false);
    R point=a.total+b.total,major=a.major+b.major;
    // 4**q is exactly 2**(2q) for the fixed q.
    R eps=8*major;
    arb_mul_2exp_si(eps.a,eps.a,-2*c.q);
    R value=c.near?(point+error(eps))*2/(c.r*c.r)/c.factor:
                         (point+error(eps))*2/(c.r*c.r*c.factor);
    need(finite(value),"nonfinite final value");
    return {value,a.panels,b.panels,c.cert_ns,c.quad_ns,c.trace};
}
struct Integer {
    fmpz_t n;
    Integer(){fmpz_init(n);}
    ~Integer(){fmpz_clear(n);}
    Integer(const Integer&)=delete;Integer& operator=(const Integer&)=delete;
};
R dyadic(std::istream& is){
    std::string a;long expo;
    need(bool(is>>a>>expo)&&a.size()<4096&&expo>=-100000&&expo<=100000,"dyadic input");
    Integer n;need(fmpz_set_str(n.n,a.c_str(),10)==0,"integer input");
    R r;arb_set_fmpz(r.a,n.n);arb_mul_2exp_si(r.a,r.a,expo);return r;
}
R readball(std::istream& is){
    R mid=dyadic(is),rad=dyadic(is);
    need(le(R(0),rad),"radius");
    arb_add_error(mid.a,rad.a);
    return mid;
}
std::string str(const Integer& a){
    char* s=fmpz_get_str(nullptr,10,a.n);
    need(s!=nullptr,"integer serialization");
    std::string v(s);flint_free(s);return v;
}
std::string serialize(const Output& o){
    Integer lo,hi,e;
    // Exact dyadic endpoints of the Arb enclosure (not nearest double).
    arb_get_interval_fmpz_2exp(lo.n,hi.n,e.n,o.value.a);
    std::ostringstream s;s<<str(lo)<<' '<<str(hi)<<' '<<str(e)<<' '
        <<o.first<<' '<<o.second<<' '<<o.cert<<' '<<o.quad<<' '<<o.trace;
    return s.str();
}
int put(const std::string& s,char* dst,size_t n){
    if(!dst||n<=s.size())return -2;
    std::memcpy(dst,s.c_str(),s.size()+1);return 0;
}
} // namespace p
extern "C" {
const char* p_flint_version(){return FLINT_VERSION;}
int p_eval(int j,int central,const char* input,char* dst,size_t n){
    try{
        p::need(input!=nullptr&&(central==0||central==1),"invalid call");
        std::istringstream is(input);
        p::R s=p::readball(is),t=p::readball(is),r=p::readball(is),beta=p::readball(is);
        p::need(j>=0&&j<=4,"table");
        std::vector<p::Node> ns;
        for(int i=0;i<(j==0?24:j==1?20:16);i++){
            p::R z=p::readball(is),w=p::readball(is);ns.push_back({z,w});
        }
        std::string extra;p::need(!(is>>extra),"extra input");
        p::Context c(j,central,s,t,r,beta,std::move(ns));
        p::RP=p::Rep();p::LEG=true;
        p::Piece A=p::integrate(c,c.near),B; if(c.near)B=p::integrate(c,false);
        p::LEG=false; std::ostringstream o;
        o<<A.panels<<' '<<B.panels<<' '<<p::RP.acc<<' '<<p::RP.bad<<' '<<p::RP.fixed<<' '<<p::RP.open<<' '<<p::RP.maxdepth<<' '<<p::RP.cells<<' '<<p::RP.viol<<' '<<c.trace;
        return p::put(o.str(),dst,n);
    }catch(const std::exception& e){p::put(e.what(),dst,n);return -1;}
}
int p_controls(){
    using namespace p;
    try{
        // Use exactly the production ratio and sector predicates.
        V3<Z> zero{Z(error(R(1)),error(R(1))),Z(0),Z(0)};
        V3<Z> wide{Z(R(1),error(R(1))),Z(0),Z(0)};
        // Its squared norm crosses the principal square-root cut.
        V3<Z> cut{Z(error(rat(1,16)),R(1)),Z(0),Z(0)};
        V3<Z> safe{Z(R(1),rat(1,8)),Z(0),Z(0)};
        return (!good(zero)?1:0)|(!good(wide)?2:0)|(!good(cut)?4:0)|
               (good(safe)?8:0)|(!sector(Z(R(1),error(R(1))))?16:0);
    }catch(...){return 0;}
}
}
