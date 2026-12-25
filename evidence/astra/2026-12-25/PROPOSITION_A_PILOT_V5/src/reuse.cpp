// Centre-only copy of entry.cpp. Diff: read previously completed point integrals.
#include "derivatives.hpp"
#include <cassert>

const std::array<std::string,6> names={"H_s","H_t","H_r","e2_s","e2_t","e2_r"};
inline void map_json(std::ostream& o,const Fields& f){
    o<<"{";bool comma=false;for(auto& item:f){if(comma)o<<",";comma=true;o<<"\""<<item.first<<"\":"<<item.second;}o<<"}";
}
inline void record_json(std::ostream& o){
    o<<"{";bool comma=false;for(auto& item:records){if(comma)o<<",";comma=true;o<<"\""<<item.first<<"\":"<<item.second;}o<<"}";
}
void joint_record(Derivatives& d,const Six& v,double secs,bool complete,const std::string& tag){
    auto& z=d.stats;std::ostringstream o;
    o<<std::setprecision(15)<<"{\"q\":"<<d.degree<<",\"complete\":"<<(complete?"true":"false")
     <<",\"joint_integral_cpu_s\":"<<secs<<",\"ellipse_cpu_s\":"<<z.ellipse_cpu
     <<",\"panels\":"<<z.panels<<",\"nodes\":"<<z.nodes<<",\"directions\":"<<z.directions
     <<",\"rectangles\":"<<z.rectangles<<",\"uniform\":"<<z.uniform<<",\"fallback_panels\":"<<z.fallback
     <<",\"physical_box\":["<<d.s<<","<<d.t<<","<<d.r<<"],\"channels\":{";
    for(int j=d.onlyE?3:0;j<6;j++){
        if(j!=(d.onlyE?3:0))o<<",";
        o<<"\""<<names[j]<<"\":{\"value\":"<<v[j]<<",\"width\":"<<width(v[j])
         <<",\"panels\":"<<z.panels<<",\"nodes\":"<<z.nodes<<",\"fallback_panels\":"<<z.fallback
         <<",\"integral_cpu_s\":null,\"widths\":{\"nodes\":"<<z.node_width[j]
         <<",\"angular\":"<<z.angle_width[j]<<",\"fallback\":"<<z.fallback_width[j]
         <<",\"unvisited\":"<<z.unvisited_width[j]<<"}}";
    }
    o<<"}}";records[tag]=o.str();
}

// One process for E on the supplied extension. No H channel is evaluated.
void e_stage(int axis,int q,const array<Q,6>& b,Fields& f){
    array<Q,3> m,half;
    for(int j=0;j<3;j++){
        m[j]=(b[2*j]+b[2*j+1])/2;
        half[j]=(b[2*j+1]-b[2*j])/2;
        f["mid_"+names[j+3]]=I(m[j]);
    }
    Constants c(axis==1?Q(1):b[1]);
    I E=integral(axis,I(m[0]),I(m[1]),m[2],m[2],q,0,Quantity::E2,c,f,"center");
    f["e2_center"]=E;
    static Fvalues values;
    Derivatives d(axis,I(b[0],b[1]),I(b[2],b[3]),b[4],b[5],q,values,true);
    double start=cpu_time();
    Six a=d.integrate();
    joint_record(d,a,cpu_time()-start,true,"expanded");
    for(int j=0;j<3;j++){
        string name=names[j+3];
        f[name]=a[j+3];
        f[name+"_term"]=I(-half[j],half[j])*a[j+3];
        E=E+f[name+"_term"];
    }
    f["E_star"]=E;
}
static Integrals reuse;
void stage(int axis,int q,const array<Q,6>& b,Fields& f) {
    I s(b[0],b[1]),t(b[2],b[3]),r(b[4],b[5]);
    Constants c(axis==1?Q(1):b[1]);f["K"]=c.k;f["C1_constant"]=c.c1;f["C2_constant"]=c.c2;f["C3_constant"]=c.c3;
    std::array<Q,3> m,half;
    for(int j=0;j<3;j++){m[j]=(b[2*j]+b[2*j+1])/2;half[j]=(b[2*j+1]-b[2*j])/2;}
    // Old direct/cap and transfer; short axis has the additional full-angle C1.
    Q eta=b[4]>=Q(3,4)?cap_radius(q):Q(0);
    Integrals direct=integrate(axis,s,t,b[4],b[5],q,eta,false,c,f,"box");
    f["g_direct"]=direct.first;f["H_direct"]=direct.first/r;f["e2_direct"]=direct.second;
    I g=direct.first,e2=direct.second;
    if(eta>0){
        auto end=integrate(axis,s,t,1,1,q,0,false,c,f,"end");
        Q delta=1-b[4];
        I transfer_cap=c.c2*I(delta)*(1+1/sqrtI(I(b[4])))/2;
        I transfer_outer=c.c3*I(delta)*logI(2/I(delta))/(2*I(b[4]));
        f["T"]=end.first;f["N"]=end.second;f["eta"]=I(eta);
        f["transfer_cap"]=transfer_cap;f["transfer_outer"]=transfer_outer;
        f["g_transfer"]=end.first+sym(c.c2*I(delta));
        f["H_transfer"]=f["g_transfer"]/r;
        f["e2_transfer"]=end.second+sym(transfer_cap+transfer_outer);
        g=meet(g,f["g_transfer"]);e2=meet(e2,f["e2_transfer"]);
    }
    f["H_old"]=g/r;f["e2_old"]=e2;f["Hu_direct"]=(e2-g/r)/(2*sq(r));
    // Center is a distinct physical input, full-angle (strictly interior).
    auto mid=reuse;
    I H0=mid.first/I(m[2]),E0=mid.second;
    f["H_center"]=H0;f["e2_center"]=E0;
    static Fvalues values;
    // q10: whole derivative box. q14: four shape quadrants at the same radius.
    // q16: eight subboxes. Each of the six derivatives is integrated on a
    // COMPLETE subbox, then hulls are taken. This does not change the target
    // B, its center, displacement, stopping conditions, or any leaf.
    Six v{};int nsub=q==10?1:q==14?4:8;
    for(int sub=0;sub<nsub;sub++){
        array<Q,6> x=b;
        int dim=q==10?0:q==14?2:3;
        for(int j=0;j<dim;j++){
            if((sub>>(dim-1-j))&1)x[2*j]=m[j];else x[2*j+1]=m[j];
        }
        deadline();double start=cpu_time();
        Derivatives d(axis,I(x[0],x[1]),I(x[2],x[3]),x[4],x[5],q,values);
        Six a{};
        string tag="joint_derivatives_"+std::to_string(sub);
        try{a=d.integrate();}
        catch(const BudgetExpired&){joint_record(d,d.stats.partial,cpu_time()-start,false,tag);throw;}
        joint_record(d,a,cpu_time()-start,true,tag);
        for(int h=0;h<6;h++){
            v[h]=sub==0?a[h]:I(std::min(v[h].l,a[h].l),std::max(v[h].h,a[h].h));
        }
    }
    for(int j=0;j<3;j++){
        I dx(-half[j],half[j]);f[names[j]]=v[j];f[names[j+3]]=v[j+3];
        f[names[j]+"_width"]=width(v[j]);f[names[j+3]+"_width"]=width(v[j+3]);
        f[names[j]+"_term"]=dx*v[j];f[names[j+3]+"_term"]=dx*v[j+3];
        H0=H0+dx*v[j];E0=E0+dx*v[j+3];
    }
    f["H_C1"]=H0;f["e2_C1"]=E0;
    f["Hu_C1"]=(E0-H0)/(2*sq(r));
    f["H"]=meet(f["H_old"],H0);f["e2"]=meet(f["e2_old"],E0);
    f["Hu"]=meet(meet(f["Hu_direct"],f["Hu_C1"]),(f["e2"]-f["H"])/(2*sq(r)));
}
bool intersects(const I& a,const I& b){return !(a.h<b.l||b.h<a.l);}
// Artificial exact angular cases on sphere: k=1, c=0, sin(theta)=1,
// f=atan(r)^2 along the chosen transverse direction.
void synthetic(){
    Fvalues f;
    I r(Q(1,2)),a;mpfr_atan(a.l.x,r.l.x,down);mpfr_atan(a.h.x,r.h.x,up);
    I d=1+sq(r),J1=2*a/d,J2=2*(1-2*r*a)/sq(d);
    I J3=2*(-2*a-2*r/d)/sq(d)-8*r*(1-2*r*a)/(sq(d)*d);
    I W=PI/2,Hr=W*(J2-J1/r)/r,Er=W*J3;
    for(int axis:{1,2}){
        Derivatives dv(axis,I(1),I(1),Q(1,2),Q(1,2),10,f);
        for(int az:{0,1}){
            auto vals=dv.real(Polar{I(0),I(1),I(0),I(0)},az==0?Derivatives::Az{I(1),I(0)}:Derivatives::Az{I(0),I(1)});
            // Normalized transverse directions (axis=1: 2,3; axis=2: 3,1).
            int ssign=axis==1?-1:(az==1?1:0);
            int tsign=axis==1?(az==1?-1:0):(az==0?-1:0);
            I baseH=W*(J1/r+J2),baseE=W*(2*J2+r*J3);
            assert(intersects(vals[0],ssign*baseH));assert(intersects(vals[3],ssign*baseE));
            assert(intersects(vals[1],tsign*baseH));assert(intersects(vals[4],tsign*baseE));
            assert(intersects(vals[2],Hr));assert(intersects(vals[5],Er));
        }
    }
    for(int q:{6,10,14,16}){
        I sum,moment;Rule rr(q);for(auto& node:rr.nodes){sum=sum+node.weight;moment=moment+node.weight*sq(node.z);}
        assert(intersects(sum,I(1)));assert(intersects(moment,I(Q(1,3))));
    }
    std::cout<<"artificial sphere derivative identities (two axes, two azimuths) and Gauss moments PASS\n";
}

int main(int argc,char**argv){
    Fields f;
    try {
        if(const char* x=std::getenv("ENTRY_CPU_LIMIT"))cpu_deadline=cpu_time()+std::stod(x);
        if(const char* x=std::getenv("ENTRY_WALL_LIMIT"))wall_deadline=monotonic_time()+std::stod(x);
        std::setprecision(15);
        if(argc==2&&std::string(argv[1])=="--version"){std::cout<<mpfr_get_version()<<" MPFR / "<<gmp_version<<" GMP / 128 bits\n";return 0;}
        if(argc==2&&std::string(argv[1])=="--synthetic"){synthetic();return 0;}
        bool eo=argc==10 && string(argv[9])=="E_ONLY";
        if(argc!=9&&!eo)throw std::runtime_error("usage: entry AXIS Q s0 s1 t0 t1 r0 r1");
        int axis=std::stoi(argv[1]),q=std::stoi(argv[2]);array<Q,6>b;
        for(int j=0;j<6;j++){b[j]=Q(argv[3+j]);b[j].canonicalize();}
        if((axis!=1&&axis!=2)||(q!=10&&q!=14&&q!=16)
          ||b[0]<1||b[1]>Q(16,5)||b[2]<1||b[3]>6||b[4]<0||(!eo&&b[4]==0)||b[5]>=1
          ||b[0]>b[1]||b[2]>b[3]||b[4]>b[5])throw std::domain_error("invalid interior box");
        if(eo||b[5]>Q(1,4)||q==10)return 2;
        Q g0,g1,e0,e1;
        if(!(std::cin>>g0>>g1>>e0>>e1))return 2;
        reuse={I(g0,g1),I(e0,e1),I(0)};
        if(eo)e_stage(axis,q,b,f);else stage(axis,q,b,f);
        std::cout<<"{\"status\":\"COMPLETE\",\"fields\":";map_json(std::cout,f);
        std::cout<<",\"_integrals\":";record_json(std::cout);std::cout<<"}\n";return 0;
    }catch(const BudgetExpired&){
        std::cout<<"{\"status\":\"BUDGET\",\"fields\":";map_json(std::cout,f);
        std::cout<<",\"_integrals\":";record_json(std::cout);std::cout<<"}\n";return 4;
    }catch(const std::domain_error&e){
        std::cerr<<e.what()<<"\n";std::cout<<"{\"status\":\"INCONSISTENT\",\"fields\":";map_json(std::cout,f);
        std::cout<<",\"_integrals\":";record_json(std::cout);std::cout<<"}\n";return 3;
    }catch(const std::exception&e){
        std::cerr<<e.what()<<"\n";std::cout<<"{\"status\":\"PARTIAL\",\"fields\":";map_json(std::cout,f);
        std::cout<<",\"_integrals\":";record_json(std::cout);std::cout<<"}\n";return 2;
    }
}
