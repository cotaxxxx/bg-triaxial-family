#pragma once
#include "quadrature.hpp"
using std::array;
using std::string;
using Fields=std::map<string,I>;
inline std::map<string,string> records;
inline Q cap_radius(int q){return Q(1,q==6?16:q==10?64:q==14?256:1024);}
struct Integrals {I first,second,fourth;};
inline I integral(int axis,const I& s,const I& t,const Q& lo,const Q& hi,
               int degree,Q eta,Quantity kind,const Constants& c,Fields& f,const string& tag){
    double start=cpu_time();
    if(lo==1 && hi==1)eta=0;
    if(hi==1 && lo<1 && eta==0)throw std::domain_error("contact requires cap");
    Shape shape(axis,s,t,lo,hi,eta);
    static Fvalues values;
    Evaluation e(shape,kind,degree,values);
    I outside,cap;
    if(eta>0){
        if(kind==Quantity::E4)throw std::domain_error("fourth order outside center");
        cap=kind==Quantity::G?c.c1*I(eta*eta/4):c.c2*I(eta)/(2*sqrtI(I(lo)));
    }
    try{outside=e.integrate(degree);}
    catch(const BudgetExpired&){
        std::cout<<"{\"incomplete_integral\":\""<<tag<<"\",\"panels\":"<<e.stats.panels
                 <<",\"nodes\":"<<e.stats.nodes<<",\"directions\":"<<e.stats.directions
                 <<",\"rectangles\":"<<e.stats.rectangles<<",\"ellipse_cpu_s\":"<<e.stats.check_cpu
                 <<",\"partial_value\":"<<e.stats.partial+symmetric(cap)
                 <<",\"widths\":{\"nodes\":"<<e.stats.node_width<<",\"angular\":"<<e.stats.angular_width
                 <<",\"cap\":"<<2*top(cap)<<",\"fallback\":"<<e.stats.fallback_width
                 <<",\"unvisited\":"<<e.stats.unvisited_width<<"},\"finished_integrals\":{";
        bool comma=false;for(const auto& r:records){if(comma)std::cout<<",";comma=true;std::cout<<"\""<<r.first<<"\":"<<r.second;}
        std::cout<<"}}\n";throw;
    }
    string name=kind==Quantity::G?"g":kind==Quantity::E2?"e2":"e4";
    f[tag+"_outside_"+name]=outside;f[tag+"_cap_"+name]=cap;
    I result=outside+symmetric(cap);auto& v=e.stats;
    std::ostringstream out;
    out<<std::setprecision(15)<<"{\"q\":"<<degree<<",\"panels\":"<<v.panels<<",\"nodes\":"<<v.nodes
       <<",\"fallback_panels\":"<<v.fallback<<",\"directions\":"<<v.directions<<",\"rectangles\":"<<v.rectangles
       <<",\"uniform\":"<<v.uniform<<",\"ellipse_cpu_s\":"<<v.check_cpu<<",\"integral_cpu_s\":"<<cpu_time()-start
       <<",\"radius\":"<<I(lo,hi)<<",\"eta\":"<<I(eta)<<",\"value\":"<<result
       <<",\"widths\":{\"nodes\":"<<v.node_width<<",\"angular\":"<<v.angular_width
       <<",\"cap\":"<<2*top(cap)<<",\"fallback\":"<<v.fallback_width<<"}}";
    records[tag+"_"+name]=out.str();
    return result;
}
inline Integrals integrate(int axis,const I&s,const I&t,const Q&lo,const Q&hi,int q,Q eta,
                           bool fourth,const Constants& c,Fields& f,const string& tag){
    Integrals v;
    if(!fourth)v.first=integral(axis,s,t,lo,hi,q,eta,Quantity::G,c,f,tag);
    v.second=integral(axis,s,t,lo,hi,q,eta,Quantity::E2,c,f,tag);
    if(fourth)v.fourth=integral(axis,s,t,lo,hi,q,eta,Quantity::E4,c,f,tag);
    return v;
}
inline void measurement(const string& target,int axis,int q,const array<Q,6>& b,Fields& f){
    I s(b[0],b[1]),t(b[2],b[3]);
    Constants c(axis==1?Q(1):b[1]);
    f["K"]=c.k;f["C1"]=c.c1;f["C2"]=c.c2;f["C3"]=c.c3;
    const Q& lo=b[4];const Q& hi=b[5];
    Q eta=lo>=Q(3,4)&&lo!=1?cap_radius(q):Q(0);
    if(target=="e2")f["e2"]=integral(axis,s,t,lo,hi,q,eta,Quantity::E2,c,f,"point");
    else if(target=="B"&&hi==0)f["B"]=integral(axis,s,t,lo,hi,q,0,Quantity::E4,c,f,"point")/6;
    else if(target=="H"&&lo>0)f["H"]=integral(axis,s,t,lo,hi,q,eta,Quantity::G,c,f,"direct")/I(lo,hi);
    else throw std::runtime_error("unsupported diagnostic quantity");
}
