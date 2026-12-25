#pragma once
#include "real_rules.hpp"
#include <iomanip>
#include <iostream>
#include <sstream>
#include <ctime>
#include <string>
#include <utility>

enum class Quantity { G, E2, E4 };
struct Constants {
    I k,c1,c2,c3;
    explicit Constants(const Q& K):k(K) {
        I a=2+2*PI/sqrtI(I(3));
        c1=sq(PI)/4+PI*k;
        c2=2*PI*k+a*sq(k);
        c3=3*a*sq(k)+(4*PI+4*sqrtI(I(3)))*sq(k)*k;
    }
};
inline double cpu_time(){
    timespec v{}; if(clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&v))throw std::runtime_error("clock");
    return v.tv_sec+v.tv_nsec*1e-9;
}
struct BudgetExpired {};
inline double monotonic_time(){
    timespec t{};clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;
}
inline double cpu_deadline=1e100,wall_deadline=1e100;
inline void deadline(){
    if(cpu_time()>=cpu_deadline || monotonic_time()>=wall_deadline)throw BudgetExpired{};
}
struct Stats {
    long panels=0,nodes=0,directions=0,rectangles=0,uniform=0,fallback=0;
    double check_cpu=0;
    I node_width,angular_width,fallback_width,unvisited_width,partial;
};
struct Shape {
    I aa,bb,cc,ia,ib,ic,r,normal_floor,Dfloor;
    I offset,span,threshold;
    bool endpoint;
    Shape(int axis,const I& s,const I& t,const Q& lo,const Q& hi,const Q& eta):
        r(lo,hi),endpoint(lo==1 && hi==1) {
        std::array<I,3> axes={I(1),sq(s),sq(s*t)};
        int i=axis-1;
        aa=axes[i];bb=axes[(i+1)%3];cc=axes[(i+2)%3];
        ia=1/aa;ib=1/bb;ic=1/cc;
        normal_floor=bottom(1/axes[2]);
        I h=endpoint?I(1):I(std::max(Q(1-hi),Q(eta/2)));
        Dfloor=bottom(sq(h));
        threshold=bottom(h/(17*top(s*t)));
        if(eta>0){
            I a(eta/2);
            mpfr_asin(offset.l.x,a.l.x,down);mpfr_asin(offset.h.x,a.h.x,up);
            offset=2*offset/PI;
        }
        span=1-offset;
    }
};
struct Polar {I c,s,ch,sh;};
struct Azimuth {I B,Bn;};
struct Evaluation {
    Shape a; Quantity what; Rule rule; Fvalues& values; AngleCache angles;
    using K=std::pair<int,int>;
    std::map<K,std::vector<Polar>> pcache;
    std::map<K,std::vector<Azimuth>> acache;
    Stats stats;
    Evaluation(const Shape& s,Quantity q,int degree,Fvalues& f):
        a(s),what(q),rule(degree),values(f),angles{a.offset,a.span,{}} {}
    Polar polar(const I& x)const{
        return {trig(x,true),trig(x,false),a.endpoint?trig(x/2,true):I(0),a.endpoint?trig(x/2,false):I(0)};
    }
    Azimuth azimuth(const I& y)const{
        I c=sq(trig(y,true)),s=sq(trig(y,false));
        return {weighted(a.bb,a.cc,c,s),weighted(a.ib,a.ic,c,s)};
    }
    const std::vector<Polar>& polars(Range x){
        K k{x.d,x.j};auto it=pcache.find(k);if(it!=pcache.end())return it->second;
        std::vector<Polar> ps;
        for(const auto& n:rule.nodes)ps.push_back(polar(a.offset+a.span*(x.mid()+x.half()*n.z)));
        return pcache.emplace(k,std::move(ps)).first->second;
    }
    const std::vector<Azimuth>& azimuths(Range y){
        K k{y.d,y.j};auto it=acache.find(k);if(it!=acache.end())return it->second;
        std::vector<Azimuth> vs;
        for(const auto& n:rule.nodes)vs.push_back(azimuth((y.mid()+y.half()*n.z)/2));
        return acache.emplace(k,std::move(vs)).first->second;
    }
    I real(const Polar& p,const Azimuth& v){
        I N=floor_at(a.ia*sq(p.c)+sq(p.s)*v.Bn,a.normal_floor.l);
        I D=floor_at(a.endpoint?a.aa*sq(p.sh)+sq(p.ch)*v.B:
                     a.aa*sq(p.c-a.r)+sq(p.s)*v.B,a.Dfloor.l);
        I U=1/sqrtI(D*N),k=1-a.r*p.c,l=a.aa/D;
        I gam=(a.endpoint?p.sh:k)*U;
        int order=what==Quantity::G?1:what==Quantity::E2?2:4;
        auto F=values.at(gam,order);
        if(a.endpoint){
            I w=2*p.sh,vel=l/2,b1=-p.c*U-w*gam*vel;
            I W=PI*p.ch*a.span;
            if(what==Quantity::G)return W*(-w*p.c*F[0]/2-sq(w)*F[1]*b1/4);
            if(what==Quantity::E4)throw std::logic_error("fourth derivative at contact");
            I b2=2*p.c*w*U*vel+gam*(3*sq(w*vel)-l);
            return W*(p.c*F[1]*b1+w*(F[2]*sq(b1)-F[1]*b2)/4);
        }
        I W=PI*p.s*a.span/2,vel=l*(a.r-p.c),g1=-p.c*U-gam*vel;
        if(what==Quantity::G)return W*(-p.c*F[0]-k*F[1]*g1);
        I v2=3*sq(vel)-l,g2=2*p.c*U*vel+gam*v2;
        if(what==Quantity::E2)return W*(2*p.c*F[1]*g1+k*(F[2]*sq(g1)-F[1]*g2));
        I v3=9*vel*l-15*sq(vel)*vel;
        I v4=9*sq(l)-90*sq(vel)*l+105*sq(sq(vel));
        I g3=gam*v3-3*p.c*U*v2,g4=gam*v4-4*p.c*U*v3;
        I d3=-F[3]*sq(g1)*g1+3*F[2]*g1*g2-F[1]*g3;
        I d4=F[4]*sq(sq(g1))-6*F[3]*sq(g1)*g2+3*F[2]*sq(g2)+4*F[2]*g1*g3-F[1]*g4;
        return W*(k*d4-4*p.c*d3);
    }
    I major(const I& c,const I& k,const I& U,const I& gamma,const I& vel,const I& l,
            const I& W,const I& w)const {
        if(a.endpoint){
            I b1=c*U+w*gamma*vel;
            if(what==Quantity::G)return top(W*(w*c*5/2+sq(w)*5*b1/4));
            I b2=2*c*w*U*vel+gamma*(3*sq(w*vel)+l);
            return top(W*(5*c*b1+w*(6*sq(b1)+5*b2)/4));
        }
        I g1=c*U+gamma*vel;
        if(what==Quantity::G)return top(W*(c*5+k*5*g1));
        I v2=3*sq(vel)+l,g2=2*c*U*vel+gamma*v2;
        if(what==Quantity::E2)return top(W*(2*c*5*g1+k*(6*sq(g1)+5*g2)));
        I v3=9*vel*l+15*sq(vel)*vel;
        I v4=9*sq(l)+90*sq(vel)*l+105*sq(sq(vel));
        I g3=gamma*v3+3*c*U*v2,g4=gamma*v4+4*c*U*v3;
        I d3=19*sq(g1)*g1+18*g1*g2+5*g3;
        I d4=93*sq(sq(g1))+114*sq(g1)*g2+18*sq(g2)+24*g1*g3+5*g4;
        return top(W*(k*d4+4*c*d3));
    }
    I rectangle(const Panel& p,int dir,int ti,int vi){
        stats.rectangles++;
        const Ang& u=angles.angle(p.theta,false,dir==0,a.endpoint,ti);
        const Ang& v=angles.angle(p.phi,true,dir==1,false,vi);
        Z B=weighted(a.bb,a.cc,square(v.c),square(v.s));
        Z Bn=weighted(a.ib,a.ic,square(v.c),square(v.s));
        Z N=square(u.c)*Z(a.ia)+square(u.s)*Bn;
        Z D=a.endpoint?square(u.sh)*Z(a.aa)+square(u.ch)*B:
            square(u.c-Z(a.r))*Z(a.aa)+square(u.s)*B;
        if(!positive(D.re)||!positive(N.re))return I(0);
        Z U=invroot(D)*invroot(N),k=Z(I(1))-Z(a.r)*u.c,gam=(a.endpoint?u.sh:k)*U;
        if(mpfr_cmp_d(mag(Z(I(1))-gam).h.x,1.5)>0)return I(0);
        I l=top(a.aa/bottom(D.re)),vel=a.endpoint?l/2:l*mag(Z(a.r)-u.c);
        I W=PI*top(a.span)*(a.endpoint?mag(u.ch):mag(u.s)/2);
        return major(mag(u.c),mag(k),mag(U),mag(gam),vel,l,W,2*mag(u.sh));
    }
    I uniform_bound()const {
        I l=2*top(a.aa)/a.Dfloor;
        I U=2/sqrtI(a.Dfloor*a.normal_floor);
        return major(I(2),I(3),U,I(2),a.endpoint?l/2:3*l,l,I(4),I(3));
    }
    I direction(const Panel& p,int dir,const I& uniform){
        stats.directions++;
        I M=rectangle(p,dir,0,0);
        if(positive(M)&&mpfr_cmp(M.h.x,uniform.h.x)<=0)return M;
        Range span=dir==0?p.theta:p.phi;
        I edge=PI*dyadic(1,span.d+(dir==1))*(dir==0?a.span:I(1));
        if(mpfr_cmp(edge.h.x,a.threshold.l.x)<=0){stats.uniform++;return uniform;}
        I bound;
        for(int ti:{-1,1})for(int vi:{-1,1}){
            M=rectangle(p,dir,ti,vi);
            if(!positive(M)||mpfr_cmp(M.h.x,uniform.h.x)>0)return I(0);
            bound=I(std::max(bound.h,M.h),std::max(bound.h,M.h));
        }
        return bound;
    }
    I integrate(int degree){
        std::vector<Panel> pending(1);
        I nodesum,err,fallback_bound;
        const I uniform=uniform_bound(),factor=dyadic(8,2*degree);
        I covered;
        try{while(!pending.empty()){
            deadline();
            Panel p=pending.back();pending.pop_back();
            const double start=cpu_time();
            I mx=direction(p,0,uniform),my=direction(p,1,uniform);
            stats.check_cpu+=cpu_time()-start;
            bool fx=!positive(mx),fy=!positive(my);
            I area=dyadic(1,p.theta.d+p.phi.d);
            if(fx||fy){
                int dir=fx&&fy?(p.theta.d<=p.phi.d?0:1):(fx?0:1);
                Range part=dir==0?p.theta:p.phi;
                if(part.d<12){
                    for(int i:{1,0}){
                        Panel child=p;(dir==0?child.theta:child.phi)=part.child(i);
                        pending.push_back(child);
                    }
                    continue;
                }
                I x=a.offset+a.span*(p.theta.mid()+symmetric(p.theta.half()));
                I y=(p.phi.mid()+symmetric(p.phi.half()))/2;
                fallback_bound=fallback_bound+area*real(polar(x),azimuth(y));
                covered=covered+area;stats.fallback++;stats.panels++;continue;
            }
            const auto& ps=polars(p.theta);const auto& vs=azimuths(p.phi);
            I subtotal;
            for(size_t i=0;i<ps.size();i++){
                deadline();
                I row;
                for(size_t j=0;j<vs.size();j++)row=row+rule.nodes[j].weight*real(ps[i],vs[j]);
                stats.nodes+=vs.size();
                subtotal=subtotal+rule.nodes[i].weight*row;
            }
            nodesum=nodesum+area*subtotal;
            err=err+area*(mx+my)*factor;
            covered=covered+area;stats.panels++;
        }}catch(const BudgetExpired&){
            I rest=(1-covered)*uniform;
            stats.node_width=width(nodesum);stats.angular_width=2*top(err);
            stats.fallback_width=width(fallback_bound);stats.unvisited_width=2*top(rest);
            stats.partial=nodesum+symmetric(err)+fallback_bound+symmetric(rest);
            throw;
        }
        stats.node_width=width(nodesum);stats.angular_width=2*top(err);
        stats.fallback_width=width(fallback_bound);
        return nodesum+symmetric(err)+fallback_bound;
    }
};
