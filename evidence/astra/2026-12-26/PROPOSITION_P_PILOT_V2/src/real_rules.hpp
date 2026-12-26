#pragma once
#include "angular.hpp"
#include "nodes.hpp"

struct Fvalues {
    std::array<std::array<I,8>,97> cf;
    std::map<int,std::array<I,8>> table;
    Fvalues() {
        Q c(2);
        for(int k=1;k<=96;k++) {
            long fall=1;
            for(int j=0;j<=7 && j<=k;j++){
                cf[k][j]=I(c*fall);fall*=k-j;
            }
            c*=Q(k*k,(k+1)*(2*k+1));
        }
    }
    std::array<I,6> at_z(const I& z,int order) {
        I scaled=z*256;int bin=mpfr_get_si(scaled.l.x,MPFR_RNDD);
        I base=dyadic(bin,8),delta=z-base;
        auto it=table.find(bin);
        if(it==table.end()){
            std::array<I,8> row;
            for(int j=0;j<=7;j++){
                I sum;
                for(int k=96;k>=j;k--)sum=sum*base+cf[k][j];
                row[j]=sum+I(Q(0),Q(16L*97*97*97*97*97*97*97)/(mpz_class(1)<<97));
            }
            it=table.emplace(bin,row).first;
        }
        const auto& row=it->second;
        I d3=sq(delta)*delta;
        std::array<I,6> out;
        for(int j=0;j<=order;j++) {
            const int tail[]={8,32,160,960,6720,53760}; // 8 (j+3)! / 6
            out[j]=row[j]+delta*(row[j+1]+delta*row[j+2]/2)+d3*I(Q(0),Q(tail[j]));
        }
        return out; // derivatives with respect to z=1-gamma
    }
    std::array<I,6> at(const I& gamma,int order){
        I z=1-meet(gamma,I(Q(0),Q(1)));
        I scaled=z*256;
        if(mpfr_get_si(scaled.l.x,down)==mpfr_get_si(scaled.h.x,down))return at_z(z,order);
        auto lo=at_z(bottom(z),order),hi=at_z(top(z),order);
        for(int j=0;j<=order;j++)lo[j]=I(lo[j].l,hi[j].h);
        return lo;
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
