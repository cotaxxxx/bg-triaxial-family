#pragma once
#include "v2/driver.hpp"

// Six integrals, ordered H_s,H_t,H_r,e2_s,e2_t,e2_r.
// All functions are derivatives of the FULL-ANGLE weighted integrand.
// Axis-normalized D,N leave D*N invariant; D in this file is squared length.
using Six=std::array<I,6>;
struct DVStats {
    long panels=0,nodes=0,directions=0,rectangles=0,uniform=0,fallback=0;
    double ellipse_cpu=0;
    Six node_width{},angle_width{},fallback_width{},partial{},unvisited_width{};
};

inline I fraction(const I& a,const I& b) {
    // a,b nonnegative and a+b>0 at every actual input.
    I lo=bottom(a),hi=top(a),bl=bottom(b),bh=top(b);
    I lden=lo+bh,hden=hi+bl;
    I L=positive(lden)?lo/lden:I(0), U=positive(hden)?hi/hden:I(1);
    return meet(I(L.l,U.h),I(Q(0),Q(1)));
}
struct Derivatives {
    int axis,degree;
    bool onlyE;
    I s,t,r,aj,ak,ij,ik,normal_floor,Dfloor,threshold;
    Rule rule;
    Fvalues& values;
    AngleCache angles{I(0),I(1),{}};
    DVStats stats;
    std::map<std::pair<int,int>,std::vector<Polar>> pcache;
    struct Az { I cj,sk; };
    std::map<std::pair<int,int>,std::vector<Az>> acache;

    Derivatives(int i,const I& ss,const I& tt,const Q& lo,const Q& hi,int q,Fvalues& f,bool eOnly=false)
      :axis(i),degree(q),onlyE(eOnly),s(ss),t(tt),r(lo,hi),
       aj(axis==1?sq(s):sq(t)),ak(axis==1?sq(s*t):1/sq(s)),
       ij(1/aj),ik(1/ak),rule(q),values(f) {
        if(lo<0||(!onlyE&&lo==0)||hi>=1)throw std::domain_error("C1 requires 0<r<1");
        I L=axis==1?I(1):sq(s);
        normal_floor=bottom(L/sq(s*t)); Dfloor=bottom(I(Q((1-hi)*(1-hi)))/L);
        threshold=bottom(I(Q(1-hi))/(17*top(s*t)));
    }
    Polar polar(const I& x)const {return {trig(x,true),trig(x,false),I(0),I(0)};}
    Az azimuth(const I& y)const { return {sq(trig(y,true)),sq(trig(y,false))};}
    const std::vector<Polar>& polars(Range x) {
        auto key=std::make_pair(x.d,x.j);auto it=pcache.find(key);
        if(it!=pcache.end())return it->second;
        std::vector<Polar> a;for(auto& n:rule.nodes)a.push_back(polar(x.mid()+x.half()*n.z));
        return pcache.emplace(key,std::move(a)).first->second;
    }
    const std::vector<Az>& azimuths(Range x) {
        auto key=std::make_pair(x.d,x.j);auto it=acache.find(key);
        if(it!=acache.end())return it->second;
        std::vector<Az> a;for(auto& n:rule.nodes)a.push_back(azimuth((x.mid()+x.half()*n.z)/2));
        return acache.emplace(key,std::move(a)).first->second;
    }
    Six real(const Polar& z,const Az& az) {
        I c=z.c, sn2=sq(z.s), ca2=sq(c), delta=r-c;
        I d0=sq(delta),d1=aj*sn2*az.cj,d2=ak*sn2*az.sk;
        I n0=ca2,n1=ij*sn2*az.cj,n2=ik*sn2*az.sk;
        I dt=meet(sn2*weighted(aj,ak,az.cj,az.sk),d1+d2),nt=meet(sn2*weighted(ij,ik,az.cj,az.sk),n1+n2);
        I D=floor_at(meet(d0+dt,d0+d1+d2),Dfloor.l);
        I N=floor_at(meet(n0+nt,n0+n1+n2),normal_floor.l);
        I U=1/sqrtI(D*N), k=meet(1-r*c,(1-r)+r*(1-c)),gam=meet(k*U,I(Q(0),Q(1)));
        I l=1/D,v=l*delta;
        auto F=values.at(gam,3); // derivatives with respect to z=1-gamma
        I W=PI*z.s/2; // exact real weight is nonnegative
        I g1=-c*U-gam*v, v2=3*sq(v)-l,
          g2=2*c*U*v+gam*v2,
          g3=gam*v*(9*l-15*sq(v))-3*c*U*v2;
        I J1=-c*F[0]-k*F[1]*g1;
        I J2=2*c*F[1]*g1+k*(F[2]*sq(g1)-F[1]*g2);
        I J3=-3*c*(F[2]*sq(g1)-F[1]*g2)
             +k*(-F[3]*sq(g1)*g1+3*F[2]*g1*g2-F[1]*g3);

        // Shape p=U_sigma/U, R=l_sigma/l; v_sigma=Rv.
        // In normalized coordinates D_sigma/D=sign*2*dfrac/sigma,
        // N_sigma/N=-sign*2*nfrac/sigma. Then
        // p=sign*(nfrac-dfrac)/sigma, R=-sign*2*dfrac/sigma.
        I As=c*F[1]*gam+k*(F[2]*gam-F[1])*g1;
        I Bs=k*F[1]*gam*v;
        I Ae=2*c*(F[1]-F[2]*gam)*g1+
            k*((2*F[2]-F[3]*gam)*sq(g1)+(F[2]*gam-F[1])*g2);
        I Be=(-2*c*F[1]*gam+k*(-2*F[2]*gam*g1-F[1]*(2*c*U+6*gam*v)))*v+k*F[1]*gam*l;
        Six out{};
        auto shape=[&](int h,const I& sig,const I& df,const I& nf,int sign) {
            I p=(nf-df)/sig, R=-2*df/sig;
            auto expr=[&](const I& A,const I& B){
                I x=meet(p*A+R*B,(nf*A-df*(A+2*B))/sig);
                return sign==1?x:-x;
            };
            if(!onlyE) out[h]=W*expr(As,Bs)/r;
            out[3+h]=W*expr(Ae,Be);
        };
        if(axis==1){
            shape(0,s,fraction(dt,d0),fraction(nt,n0),1);
            shape(1,t,fraction(d2,d0+d1),fraction(n2,n0+n1),1);
        }else{
            shape(0,s,fraction(d2,d0+d1),fraction(n2,n0+n1),-1);
            shape(1,t,fraction(d1,d0+d2),fraction(n1,n0+n2),1);
        }
        if(!onlyE) out[2]=W*(J2-J1/r)/r;
        out[5]=W*J3;
        return out;
    }

    // Positive majorants at complex angular points. C,K,U,G,V,L,W are
    // absolute majorants; P_s,P_t bound |U_sigma/U|, R_s,R_t bound |l_sigma/l|.
    Six major(const I& C,const I& K,const I& U,const I& G,const I& V,const I& L,const I& W,
              const std::array<I,2>& P,const std::array<I,2>& R)const{
        I g1=C*U+G*V,g2=2*C*U*V+G*(3*sq(V)+L),
          g3=G*(9*V*L+15*sq(V)*V)+3*C*U*(3*sq(V)+L);
        I J1=5*C+K*5*g1,J2=10*C*g1+K*(6*sq(g1)+5*g2),
          J3=3*C*(6*sq(g1)+5*g2)+K*(19*sq(g1)*g1+18*g1*g2+5*g3);
        I As=5*C*G+K*(6*G+5)*g1,Bs=K*5*G*V;
        I Ae=2*C*(5+6*G)*g1+K*((12+19*G)*sq(g1)+(6*G+5)*g2);
        I Be=(10*C*G+K*(12*G*g1+5*(2*C*U+6*G*V)))*V+K*5*G*L;
        Six o{};I rm=bottom(r);
        for(int h=0;h<2;h++){
            if(!onlyE) o[h]=top(W*(P[h]*As+R[h]*Bs)/rm);
            o[h+3]=top(W*(P[h]*Ae+R[h]*Be));
        }
        if(!onlyE) o[2]=top(W*(J2+J1/rm)/rm);
        o[5]=top(W*J3);
        return o;
    }
    Six uniform_bound()const{
        // v2 relative-variation lemma at each real physical input:
        // epsilon<=1/16 for each normalized vector; |D_complex| >=
        // (1-2epsilon-epsilon^2)D_real. The norm-squared of that vector
        // is <= (1+epsilon)^2 D_real, so |D_sigma/D| <=
        // 2(1+epsilon)^2/(1-2epsilon-epsilon^2)/sigma <3 (s,t>=1).
        // Same for N, hence |U_sigma/U|<=3 and |l_sigma/l|<=3.
        I L=2/Dfloor,U=2/sqrtI(Dfloor*normal_floor);
        return major(I(2),I(3),U,I(2),3*L,L,I(4),{I(3),I(3)},{I(3),I(3)});
    }
    bool rectangle(const Panel& p,int dir,int ti,int vi,Six& result) {
        stats.rectangles++;
        const Ang& a=angles.angle(p.theta,false,dir==0,false,ti);
        const Ang& b=angles.angle(p.phi,true,dir==1,false,vi);
        Z c=a.c, ss=square(a.s),delta=Z(r)-c;
        Z d0=square(delta),d1=Z(aj)*ss*square(b.c),d2=Z(ak)*ss*square(b.s);
        Z n0=square(c),n1=Z(ij)*ss*square(b.c),n2=Z(ik)*ss*square(b.s);
        Z D=d0+ss*weighted(aj,ak,square(b.c),square(b.s));
        Z N=n0+ss*weighted(ij,ik,square(b.c),square(b.s));
        if(!positive(D.re)||!positive(N.re))return false;
        Z U=invroot(D)*invroot(N),k=Z(I(1))-Z(r)*c,gamma=k*U;
        if(mpfr_cmp_d(mag(Z(I(1))-gamma).h.x,1.5)>0)return false;
        I L=top(1/bottom(D.re)), V=top(L*mag(delta));
        std::array<I,2>P,R;
        auto mratio=[&](int h,const I&sig,const Z& ds,const Z& ns){
            I d=mag(ds)/bottom(D.re),n=mag(ns)/bottom(N.re);
            P[h]=top((d+n)/bottom(sig)); R[h]=top(2*d/bottom(sig));
        };
        if(axis==1){mratio(0,s,d1+d2,n1+n2);mratio(1,t,d2,n2);}
        else{mratio(0,s,d2,n2);mratio(1,t,d1,n1);}
        result=major(mag(c),mag(k),mag(U),mag(gamma),V,L,top(PI*mag(a.s)/2),P,R);
        return true;
    }
    bool direction(const Panel& p,int dir,const Six& ub,Six& m) {
        stats.directions++;
        if(rectangle(p,dir,0,0,m))return true;
        Range span=dir==0?p.theta:p.phi;
        I edge=PI*dyadic(1,span.d+(dir==1));
        if(mpfr_cmp(edge.h.x,threshold.l.x)<=0){stats.uniform++;m=ub;return true;}
        Six maxm{};
        for(int ti:{-1,1})for(int vi:{-1,1}){
            Six tmp;if(!rectangle(p,dir,ti,vi,tmp))return false;
            for(int h=0;h<6;h++)maxm[h]=I(std::max(maxm[h].h,tmp[h].h),std::max(maxm[h].h,tmp[h].h));
        }
        m=maxm;return true;
    }
    Six integrate(){
        std::vector<Panel> pending(1);Six nodesum{},err{},fallback{};
        Six ub=uniform_bound();
        I factor=dyadic(8,2*degree),covered;
        try{
        while(!pending.empty()){
            deadline();Panel p=pending.back();pending.pop_back();double start=cpu_time();
            Six mx,my;bool fx=!direction(p,0,ub,mx),fy=!direction(p,1,ub,my);
            stats.ellipse_cpu+=cpu_time()-start;
            I area=dyadic(1,p.theta.d+p.phi.d);
            if(fx||fy){
                int dir=fx&&fy?(p.theta.d<=p.phi.d?0:1):(fx?0:1);
                Range a=dir==0?p.theta:p.phi;
                if(a.d<12){
                    for(int ch:{1,0}){Panel v=p;(dir==0?v.theta:v.phi)=a.child(ch);pending.push_back(v);}
                    continue;
                }
                auto v=real(polar(p.theta.mid()+symmetric(p.theta.half())),
                    azimuth((p.phi.mid()+symmetric(p.phi.half()))/2));
                for(int h=0;h<6;h++)fallback[h]=fallback[h]+area*v[h];
                stats.fallback++;stats.panels++;covered=covered+area;continue;
            }
            const auto& ps=polars(p.theta);const auto& as=azimuths(p.phi);Six subtotal{};
            for(size_t i=0;i<ps.size();i++){
                deadline();Six row{};
                for(size_t j=0;j<as.size();j++){
                    auto v=real(ps[i],as[j]);
                    for(int h=0;h<6;h++)row[h]=row[h]+rule.nodes[j].weight*v[h];
                }
                stats.nodes+=as.size();
                for(int h=0;h<6;h++)subtotal[h]=subtotal[h]+rule.nodes[i].weight*row[h];
            }
            for(int h=0;h<6;h++){
                nodesum[h]=nodesum[h]+area*subtotal[h];err[h]=err[h]+area*(mx[h]+my[h])*factor;
            }
            covered=covered+area;stats.panels++;
        }
        }catch(const BudgetExpired&){
            for(int h=0;h<6;h++){
                stats.node_width[h]=width(nodesum[h]);stats.angle_width[h]=2*top(err[h]);
                stats.fallback_width[h]=width(fallback[h]);stats.unvisited_width[h]=2*top((1-covered)*ub[h]);
                stats.partial[h]=nodesum[h]+symmetric(err[h])+fallback[h]+symmetric((1-covered)*ub[h]);
            }
            throw;
        }
        Six result;
        for(int h=0;h<6;h++){
            result[h]=nodesum[h]+symmetric(err[h])+fallback[h];
            stats.node_width[h]=width(nodesum[h]);stats.angle_width[h]=2*top(err[h]);
            stats.fallback_width[h]=width(fallback[h]);
        }
        return result;
    }
};
