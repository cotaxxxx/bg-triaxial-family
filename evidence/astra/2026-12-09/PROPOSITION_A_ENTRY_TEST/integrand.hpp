#pragma once
#include "angular.hpp"
#include "nodes.hpp"

struct Fvalues {
    std::array<std::array<I,5>,97> cf;
    std::map<int,std::array<I,5>> table;
    Fvalues() {
        Q c(2);
        for(int k=1;k<=96;k++) {
            long fall=1;
            for(int j=0;j<=4 && j<=k;j++){
                cf[k][j]=I(c*fall);fall*=k-j;
            }
            c*=Q(k*k,(k+1)*(2*k+1));
        }
    }
    std::array<I,3> at(const I& gamma,bool second) {
        I z=1-meet(gamma,I(Q(0),Q(1)));
        I scaled=z*256;int bin=mpfr_get_si(scaled.l.x,MPFR_RNDD);
        I base=dyadic(bin,8),delta=z-base;
        auto it=table.find(bin);
        if(it==table.end()){
            std::array<I,5> row;
            for(int j=0;j<=4;j++){
                I sum;
                for(int k=96;k>=j;k--)sum=sum*base+cf[k][j];
                row[j]=sum+I(Q(0),Q(16L*97*97*97*97)/(mpz_class(1)<<97));
            }
            it=table.emplace(bin,row).first;
        }
        const auto& row=it->second;
        I d3=sq(delta)*delta;
        std::array<I,3> out;
        for(int j=0;j<=(second?2:1);j++) {
            const int tail[]={8,32,160}; // 8 (j+3)! / 6
            out[j]=row[j]+delta*(row[j+1]+delta*row[j+2]/2)+d3*I(Q(0),Q(tail[j]));
        }
        return out; // derivatives with respect to z=1-gamma
    }
};
struct Node{I z,weight;};
struct Rule{
    std::vector<Node> nodes;
    explicit Rule(int q){
        int offset=q==6?0:q==10?6:q==14?16:30;
        for(int j=0;j<q;j++){
            const auto& v=rules[offset+j];
            nodes.push_back({I(Q(v[0]),Q(v[1])),I(Q(v[2]),Q(v[3]))});
        }
    }
};
struct Polar{I c,k,da,db,na,nb,velnum,weight,w;};
struct Az{I B,Bn;};
class PointIntegral{
    Shape a;
    Fvalues f;
    Rule rule;
    using Key=std::pair<int,int>;
    std::map<Key,std::vector<Polar>> polars;
    std::map<Key,std::vector<Az>> azimuths;
public:
    explicit PointIntegral(const Shape& a_,int q):a(a_),rule(q){}
    const std::vector<Polar>& polar(const Range& range){
        Key key={range.d,range.j};auto it=polars.find(key);if(it!=polars.end())return it->second;
        std::vector<Polar> ps;
        for(auto& node:rule.nodes){
            I theta=range.mid()+range.half()*node.z;
            I c=trig(theta,true),sn=trig(theta,false),s2=sq(sn),k=1-a.r*c;
            Polar p;p.c=c;p.k=k;p.na=sq(c)*a.ia;p.nb=s2;
            if(a.endpoint){
                I sh=trig(theta/2,false),ch=trig(theta/2,true);
                p.w=2*sh;p.da=sq(sh)*a.aa;p.db=sq(ch);
                p.velnum=a.aa/2;p.weight=node.weight*PI*ch;
            }else{
                p.da=a.aa*sq(c-a.r);p.db=s2;p.velnum=a.aa*(a.r-c);
                p.weight=node.weight*PI*sn/2;
            }
            ps.push_back(p);
        }
        return polars.emplace(key,std::move(ps)).first->second;
    }
    const std::vector<Az>& az(const Range& range){
        Key key={range.d,range.j};auto it=azimuths.find(key);if(it!=azimuths.end())return it->second;
        std::vector<Az> vs;
        for(auto& node:rule.nodes){
            I phi=(range.mid()+range.half()*node.z)/2;
            I c2=sq(trig(phi,true)),s2=sq(trig(phi,false));
            vs.push_back({weighted(a.bb,a.cc,c2,s2),weighted(a.ib,a.ic,c2,s2)});
        }
        return azimuths.emplace(key,std::move(vs)).first->second;
    }
    I row(const Polar& p,const std::vector<Az>& angles) {
        I sum;int j=0;
        for(auto& az:angles){
            I D=p.da+p.db*az.B,N=p.na+p.nb*az.Bn,invD=1/D;
            I U=1/sqrtI(D*N),vel=p.velnum*invD;
            I gam=(a.endpoint?p.w/2:p.k)*U;
            auto vals=f.at(gam,a.center);
            I v;
            if(a.endpoint){
                I b1=-p.c*U-p.w*gam*vel;
                v=-p.w*p.c*vals[0]/2-sq(p.w)*vals[1]*b1/4;
            }else {
                I g1=-p.c*U-gam*vel;
                if(a.center){
                    I g2=2*p.c*U*vel+gam*(3*sq(vel)-a.aa*invD);
                    v=2*p.c*vals[1]*g1+p.k*(vals[2]*sq(g1)-vals[1]*g2);
                }else v=(-p.c*vals[0]-p.k*vals[1]*g1)/a.r;
            }
            sum=sum+rule.nodes[j++].weight*v;
        }
        return p.weight*sum;
    }
};
