#include "v2/driver.hpp"
void evaluate(int axis,int zone,int n,const array<Q,6>& geo,Fields& f) {
    I s(geo[0],geo[1]),t(geo[2],geo[3]);
    const Q& lo=geo[4];const Q& hi=geo[5];
    I r(lo,hi),u=sq(r);
    Constants c(axis==1?Q(1):geo[1]);
    f["m"]=1;f["b"]=f["K"]=c.k;f["C1"]=c.c1;f["C2"]=c.c2;f["C3"]=c.c3;
    
    if(zone==0){
        auto at0=integrate(axis,s,t,0,0,n,0,true,c,f,"zero");
        auto expanded=hi==0?at0:integrate(axis,s,t,0,hi,n,0,true,c,f,"center");
        f["A"]=at0.second;f["I40"]=at0.fourth;f["B"]=at0.fourth/6;
        f["I4"]=expanded.fourth;f["expanded_r"]=I(0,hi);
        f["Hu_center"]=expanded.fourth/6;
        I spread=sym(expanded.fourth-at0.fourth);
        f["remainder"]=u*spread/6;
        f["H_center"]=at0.second+u*f["Hu_center"];
        f["H_taylor"]=at0.second+u*f["B"]+f["remainder"];
        I ux(Q(0),Q(hi*hi));
        f["E_ext_formula"]=at0.second+ux*expanded.fourth/2;
        f["E_star"]=meet(expanded.second,f["E_ext_formula"]);
        f["E_box_formula"]=at0.second+u*expanded.fourth/2;
        f["H"]=meet(meet(f["H_center"],f["H_taylor"]),f["E_star"]);
        f["Hu"]=f["Hu_center"];
        if(mpfr_sgn(f["H"].l.x)>0||mpfr_sgn(f["H"].h.x)<0)return;
        // On the enlarged radius interval e'' encloses the original physical box too.
        f["e2"]=meet(f["E_star"],f["E_box_formula"]);
        if(lo==0)return;
    }
    if(zone==1){
        I g=integral(axis,s,t,lo,hi,n,0,Quantity::G,c,f,"box");
        f["g"]=f["g_direct"]=g;f["H"]=f["H_direct"]=g/r;
        if(mpfr_sgn(f["H"].l.x)>0||mpfr_sgn(f["H"].h.x)<0)return;
        I E=integral(axis,s,t,lo,hi,n,0,Quantity::E2,c,f,"box");
        f["e2"]=f["e2_direct"]=E;
        if(mpfr_sgn(E.h.x)<0)return;
        f["Hu"]=f["Hu_direct"]=(E-f["H"])/(2*u);
        return;
    }
    Q eta=zone==2 && lo!=1?cap_radius(n):Q(0);
    I g=integral(axis,s,t,lo,hi,n,eta,Quantity::G,c,f,"box");
    f["g_direct"]=g;
    if(zone==2){
        I T=lo==1?g:integral(axis,s,t,1,1,n,0,Quantity::G,c,f,"end");
        f["T"]=T;f["eta"]=I(eta);f["r0"]=I(lo);
        Q delta=1-lo;f["delta"]=I(delta);
        f["g_transfer"]=T+sym(c.c2*I(delta));
        g=meet(g,f["g_transfer"]);
    }
    f["g"]=g;I H=g/r;
    f["H_direct"]=H;f["H"]=zone==0?meet(f["H"],H):H;
    if(mpfr_sgn(f["H"].l.x)>0||mpfr_sgn(f["H"].h.x)<0)return;
    I e2=integral(axis,s,t,lo,hi,n,eta,Quantity::E2,c,f,"box");
    f["e2_direct"]=e2;
    if(zone==2){
        I N=lo==1?e2:integral(axis,s,t,1,1,n,0,Quantity::E2,c,f,"end");
        f["N"]=N;Q delta=1-lo;I cap,outer;
        if(delta>0){
            cap=c.c2*I(delta)*(1+1/sqrtI(I(lo)))/2;
            outer=c.c3*I(delta)*logI(2/I(delta))/(2*I(lo));
        }
        f["transfer_cap"]=cap;f["transfer_outer"]=outer;f["M_pole"]=cap+outer;
        f["e2_transfer"]=N+sym(f["M_pole"]);
        e2=meet(e2,f["e2_transfer"]);
    }
    f["e2"]=zone==0?meet(f["e2"],e2):e2;
    if(mpfr_sgn(f["e2"].h.x)<0)return;
    I hu=(f["e2"]-f["H"])/(2*u);
    f["Hu_direct"]=hu;f["Hu"]=zone==0?meet(f["Hu"],hu):hu;
}
int main(int argc,char**argv){
    try{
        if(const char* c=std::getenv("PROP_A_CPU_LIMIT"))cpu_deadline=cpu_time()+std::stod(c);
        if(const char* w=std::getenv("PROP_A_WALL_LIMIT"))wall_deadline=monotonic_time()+std::stod(w);
        if(argc==2 && string(argv[1])=="--version"){
            std::cout<<mpfr_get_version()<<" MPFR / "<<gmp_version<<" GMP / 128 bits\n";return 0;
        }
        if(argc==5 && string(argv[1])=="--geometry"){
            int axis=std::stoi(argv[2]); Q s(argv[3]),t(argv[4]);s.canonicalize();t.canonicalize();
            if((axis!=1&&axis!=2)||s<1||s>Q(16,5)||t<1||t>6)throw std::runtime_error("bad geometry");
            Constants c(axis==1?Q(1):s); I logst=logI(I(Q(s*t)));
            std::cout<<"{\"m\":"<<I(1)<<",\"b\":"<<c.k<<",\"K\":"<<c.k<<",\"C1\":"<<c.c1
                     <<",\"C2\":"<<c.c2<<",\"C3\":"<<c.c3<<",\"log_st\":"<<logst<<"}\n";
            return 0;
        }
        bool direct=argc==11;
        if(argc!=10&&!direct)throw std::runtime_error("usage: axis AXIS ZONE N s0 s1 t0 t1 r0 r1");
        int axis=std::stoi(argv[1]),zone=std::stoi(argv[2]),n=std::stoi(argv[3]);
        array<Q,6> q;
        for(int j=0;j<6;j++){q[j]=Q(argv[4+j]);q[j].canonicalize();}
        if((axis!=1&&axis!=2)||zone<0||zone>2||(n!=6&&n!=10&&n!=14&&n!=16)
          ||q[0]<1||q[1]>Q(16,5)||q[2]<1||q[3]>6||q[4]<0||q[5]>1
          ||q[0]>q[1]||q[2]>q[3]||q[4]>q[5]
          ||(zone==0&&q[5]>Q(1,4))||(zone==1&&(q[4]<Q(1,4)||q[5]>Q(3,4)))
          ||(zone==2&&q[4]<Q(3,4))) throw std::runtime_error("invalid inputs");
        Fields f;
        if(direct)measurement(argv[10],axis,n,q,f);
        else evaluate(axis,zone,n,q,f);
        std::cout<<"{";bool first=true;
        for(const auto& field:f){if(!first)std::cout<<","; first=false;std::cout<<"\""<<field.first<<"\":"<<field.second;}
        std::cout<<",\"_integrals\":{";bool comma=false;
        for(const auto& item:records){if(comma)std::cout<<","; comma=true;std::cout<<"\""<<item.first<<"\":"<<item.second;}
        std::cout<<"}}\n";return 0;
    }catch(const BudgetExpired&){return 4;}
    catch(const std::domain_error&e){std::cerr<<e.what()<<"\n";return 3;}
    catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
