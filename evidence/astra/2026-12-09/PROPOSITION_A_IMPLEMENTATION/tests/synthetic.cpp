#define main axis_entry_for_test
#include "../src/axis.cpp"
#undef main
#include <cassert>
bool encloses(const I& x,const Q& a){return exact(x.l)<=a && a<=exact(x.h);}
int main(){
    // Manufactured independent rational interval endpoints, including signed zero.
    for(int a=-3;a<=3;a++)for(int b=a;b<=3;b++)
     for(int c=-3;c<=3;c++)for(int d=c;d<=3;d++){
        I x{Q(a,7),Q(b,7)},y{Q(c,9),Q(d,9)};
        for(int e:{a,b})for(int f:{c,d}){
            assert(encloses(x*y,Q(e*f,63)));
            assert(encloses(x+y,Q(9*e+7*f,63)));
            assert(encloses(x-y,Q(9*e-7*f,63)));
            if(c>0)assert(encloses(x/y,Q(9*e,7*f)));
        }
        assert(encloses(sq(x),Q(a*a,49)));
        if(a<=0&&b>=0)assert(encloses(sq(x),0));
     }
    bool caught=false;try{meet(I(1),I(2));}catch(const std::domain_error&){caught=true;}assert(caught);
    Series series;I zero(0);
    assert(encloses(series.derivative(zero,0),0));
    assert(encloses(series.derivative(zero,1),-2));
    assert(encloses(series.derivative(zero,2),Q(2,3)));
    I gg=series.derivative(I(1),0);
    assert(!(gg.h<(sq(piI())/4).l) && !((sq(piI())/4).h<gg.l));
    for(int n:{8,16,32,64}){
        assert(encloses(trig_cell(n/4-1,n,false),1));
        assert(encloses(trig_cell(n/2,n,true),-1));
    }
    std::cout<<"synthetic interval endpoints, series and angle extrema passed\n";
}
