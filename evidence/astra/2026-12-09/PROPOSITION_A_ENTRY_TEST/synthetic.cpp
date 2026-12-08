#include "integrand.hpp"
#include <cassert>
#include <iostream>
int main(){
    I x(Q(-1,3),Q(2,7));I y=x*x;
    assert(exact(y.l)<=Q(-2,21)&&exact(y.h)>=Q(1,9));
    I c=trig(I(Q(1,3),Q(2,3)),false);
    assert(exact(c.h)==1);
    I g=I(Q(1,2));Fvalues fs;auto a=fs.at(g,true);
    I target=sq(PI/3);
    assert(!(a[0].h<target.l||target.h<a[0].l));
    for(int q:{6,10,14,16}){
        Rule rule(q);I mean;
        for(auto& p:rule.nodes)mean=mean+p.weight*sq(p.z);
        assert(exact(mean.l)<=Q(1,3)&&exact(mean.h)>=Q(1,3));
    }
    Z z=invroot(Z(I(4),I(0)));assert(exact(z.re.l)==Q(1,2)&&exact(z.re.h)==Q(1,2));
    std::cout<<"synthetic interval, trig, inverse root, composition, normalized Gauss moments passed\n";
}
