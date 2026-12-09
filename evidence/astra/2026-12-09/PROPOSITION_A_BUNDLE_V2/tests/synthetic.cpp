#include "../src/driver.hpp"
#include <cassert>
bool overlap(const I& x,const I& y){return !(x.h<y.l||y.h<x.l);}
int main(){
    for(int a=-3;a<=3;a++)for(int b=a;b<=3;b++)for(int c=-3;c<=3;c++)for(int d=c;d<=3;d++){
        I x{Q(a,7),Q(b,7)},y{Q(c,9),Q(d,9)};
        for(int e:{a,b})for(int f:{c,d})assert(overlap(x*y,I(Q(e*f,63))));
    }
    Fvalues f;
    for(auto q:{Quantity::G,Quantity::E2,Quantity::E4}){
        Evaluation e(Shape(1,I(1),I(1),0,0,0),q,6,f);
        I v=e.real(e.polar(dyadic(1,1)),e.azimuth(I(0)));
        assert(overlap(v,q==Quantity::G?I(0):q==Quantity::E2?PI:-8*PI));
    }
    Evaluation endpoint(Shape(1,I(1),I(1),1,1,0),Quantity::E2,6,f);
    assert(overlap(endpoint.real(endpoint.polar(I(0)),endpoint.azimuth(I(0))),-sq(PI)));
    for(int q:{6,10,14,16}){
        I v;Rule rule(q);for(const auto& n:rule.nodes)v=v+n.weight*sq(n.z);
        assert(overlap(v,I(Q(1,3))));
    }
    std::cout<<"manufactured sphere jets, regular contact, interval products and Gauss moments passed\n";
}
