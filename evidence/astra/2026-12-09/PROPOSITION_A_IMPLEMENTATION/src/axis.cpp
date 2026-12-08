#include "interval.hpp"
#include <array>
#include <vector>
#include <map>
#include <iostream>
#include <cstdlib>
using std::array;
using std::string;
using Fields=std::map<string,I>;

struct Series {
    array<array<I,98>,5> terms;
    Series() {
        Q c(2);
        for(int n=1;n<=97;n++) {
            long falling=1;
            for(int j=0;j<=std::min(n,4);j++) {
                if(j)falling*=n-j+1;
                Q coefficient=c*falling;
                terms[j][n]=n==97?I(0,coefficient*5/2):I(coefficient);
            }
            c*=Q(n*n,(n+1)*(2*n+1));c.canonicalize();
        }
    }
    I derivative(const I& one_minus_gamma,int order) const {
        I z=terms[order][97];
        for(int n=96;n>=order;--n) {
            mpfr_fma(z.l.x,z.l.x,one_minus_gamma.l.x,terms[order][n].l.x,down);
            mpfr_fma(z.h.x,z.h.x,one_minus_gamma.h.x,terms[order][n].h.x,up);
        }
        return (order%2)?-z:z;
    }
};
struct Integrals { I first,second,fourth; };
struct Constants {
    I k,c1,c2,c3;
    explicit Constants(const Q& bound):k(bound) {
        I pi=piI(), root=sqrtI(I(3)), a=2+2*pi/root;
        c1=sq(pi)/4+pi*k;c2=2*pi*k+a*sq(k);
        c3=3*a*sq(k)+(4*pi+4*root)*sq(k)*k;
    }
};
I trig_cell(int side,int n,bool cosine) {
    // Grid boundaries contain every extremum of both trigonometric functions.
    I a(Q(2*side,n)),b(Q(2*(side+1),n));
    auto f=cosine?mpfr_cospi:mpfr_sinpi;
    Real al,ah,bl,bh;
    f(al.x,a.l.x,down);f(ah.x,a.h.x,up);
    f(bl.x,b.l.x,down);f(bh.x,b.h.x,up);
    return I(std::min(al,bl),std::max(ah,bh));
}
Integrals integrate(int axis,const I&s,const I&t,const Q&rl,const Q&rh,
                    int n,const Q&eta,bool fourth,const Series& series,
                    const Constants& c,Fields& fields,const string& tag) {
    const int i=axis-1,j=(i+1)%3,k=(i+2)%3;
    array<I,3> len={I(1),s,s*t}, len2={sq(len[0]),sq(len[1]),sq(len[2])};
    array<I,3> inv2={1/len2[0],1/len2[1],1/len2[2]};
    I r(rl,rh);
    Q begin=eta*eta/4, dx=(1-begin)/n;
    I area(Q(dx/n));
    std::vector<I> cos2,sin2;
    for(int v=0;v<n;v++){cos2.push_back(sq(trig_cell(v,n,true)));sin2.push_back(sq(trig_cell(v,n,false)));}
    I lower_b=inv2[2];
    Integrals total;
    for(int u=0;u<n;u++){
        I x(begin+u*dx,begin+(u+1)*dx),mu=1-2*x;
        I transverse=4*x*(1-x),mu2=sq(mu);
        I chord2=sq(1-r)+4*r*x;
        I ki=1-r*mu, kp=-mu, y1=2*len2[i]*(r-mu);
        for(int v=0;v<n;v++) {
            I xj=transverse*cos2[v],xk=transverse*sin2[v];
            I y0=floor_at(len2[i]*sq(mu-r)+len2[j]*xj+len2[k]*xk,chord2.l);
            I normal=sqrtI(meet(inv2[i]*mu2+inv2[j]*xj+inv2[k]*xk,I(lower_b.l,I(1).h)));
            array<I,5> V,gam,F;
            V[0]=1/sqrtI(y0);
            gam[0]=meet(ki*V[0]/normal,I(Q(0),Q(1)));
            I arg=1-gam[0];
            F[0]=series.derivative(arg,0);
            int max_order=fourth?4:2;
            const array<I,3> Y={y0,y1,len2[i]};
            const int factorial[]={1,1,2,6,24};
            I denom=2*y0*V[0];
            for(int o=1;o<=max_order;o++) {
                I residual;
                for(int m=0;m<=std::min(o,2);m++){
                    I convolution;
                    for(int a=0;a<=o-m;a++) {
                        int b=o-m-a;
                        if(a<o && b<o)convolution=convolution+V[a]*V[b];
                    }
                    residual=residual+Y[m]*convolution;
                }
                V[o]=-residual/denom;
                gam[o]=factorial[o]*(ki*V[o]+kp*V[o-1])/normal;
                F[o]=series.derivative(arg,o);
            }
            I g1sq=sq(gam[1]), f2=F[2]*g1sq+F[1]*gam[2];
            total.first=total.first+area*(kp*F[0]+ki*F[1]*gam[1]);
            total.second=total.second+area*(2*kp*F[1]*gam[1]+ki*f2);
            if(fourth){
                I d3=F[3]*g1sq*gam[1]+3*F[2]*gam[1]*gam[2]+F[1]*gam[3];
                I d4=F[4]*sq(g1sq)+6*F[3]*g1sq*gam[2]+3*F[2]*sq(gam[2])
                    +4*F[2]*gam[1]*gam[3]+F[1]*gam[4];
                total.fourth=total.fourth+area*(ki*d4+4*kp*d3);
            }
        }
    }
    if(eta>0) {
        fields[tag+"_outside_g"]=total.first;fields[tag+"_outside_e2"]=total.second;
        I cap_g=c.c1*I(begin),cap_e=c.c2*I(eta)/(2*sqrtI(I(rl)));
        fields[tag+"_cap_g"]=cap_g;fields[tag+"_cap_e2"]=cap_e;
        total.first=total.first+sym(cap_g);total.second=total.second+sym(cap_e);
    }
    return total;
}
void evaluate(int axis,int zone,int n,const array<Q,6>& geo,Fields& f) {
    I s(geo[0],geo[1]),t(geo[2],geo[3]);
    const Q& lo=geo[4];const Q& hi=geo[5];
    I r(lo,hi),u=sq(r);
    Constants c(axis==1?Q(1):geo[1]);
    f["m"]=1;f["b"]=f["K"]=c.k;f["C1"]=c.c1;f["C2"]=c.c2;f["C3"]=c.c3;
    Series ser;
    if(zone==0){
        auto at0=integrate(axis,s,t,0,0,n,0,true,ser,c,f,"zero");
        auto expanded=hi==0?at0:integrate(axis,s,t,0,hi,n,0,true,ser,c,f,"center");
        f["A"]=at0.second;f["I40"]=at0.fourth;f["B"]=at0.fourth/6;
        f["I4"]=expanded.fourth;f["expanded_r"]=I(0,hi);
        f["Hu_center"]=expanded.fourth/6;
        I spread=sym(expanded.fourth-at0.fourth);
        f["remainder"]=u*spread/6;
        f["H_center"]=at0.second+u*f["Hu_center"];
        f["H_taylor"]=at0.second+u*f["B"]+f["remainder"];
        f["H"]=meet(f["H_center"],f["H_taylor"]);
        f["Hu"]=f["Hu_center"];
        if(mpfr_sgn(f["H"].l.x)>0||mpfr_sgn(f["H"].h.x)<0)return;
        // On the enlarged radius interval e'' encloses the original physical box too.
        f["e2"]=expanded.second;
        if(lo==0)return;
    }
    Q eta=zone==2?Q(1,n*n/4):Q(0); // n=8,16,32,64 -> eta=1/16,...,1/1024
    auto box=integrate(axis,s,t,lo,hi,n,eta,false,ser,c,f,"box");
    I g=box.first,e2=box.second;
    f["g_direct"]=g;f["e2_direct"]=e2;
    if(zone==2){
        auto end=(lo==1&&hi==1)?box:integrate(axis,s,t,1,1,n,eta,false,ser,c,f,"end");
        if(lo==1&&hi==1)for(auto suffix:{"_outside_g","_outside_e2","_cap_g","_cap_e2"})f[string("end")+suffix]=f[string("box")+suffix];
        f["T"]=end.first;f["N"]=end.second;f["eta"]=I(eta);f["r0"]=I(lo);
        Q delta=1-lo;f["delta"]=I(delta);
        I cap,outer;
        if(delta>0) {
            cap=c.c2*I(delta)*(1+1/sqrtI(I(lo)))/2;
            outer=c.c3*I(delta)*logI(2/I(delta))/(2*I(lo));
        }
        f["transfer_cap"]=cap;f["transfer_outer"]=outer;f["M_pole"]=cap+outer;
        f["g_transfer"]=end.first+sym(c.c2*I(delta));
        f["e2_transfer"]=end.second+sym(f["M_pole"]);
        g=meet(g,f["g_transfer"]);e2=meet(e2,f["e2_transfer"]);
    }
    f["g"]=g;I H=g/r;
    f["H_direct"]=H;f["H"]=zone==0?meet(f["H"],H):H;
    if(mpfr_sgn(f["H"].l.x)>0||mpfr_sgn(f["H"].h.x)<0)return;
    f["e2"]=zone==0?meet(f["e2"],e2):e2;
    if(mpfr_sgn(f["e2"].h.x)<0)return;
    I hu=(f["e2"]-f["H"])/(2*u);
    f["Hu_direct"]=hu;f["Hu"]=zone==0?meet(f["Hu"],hu):hu;
}
int main(int argc,char**argv){
    try{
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
        if(argc!=10)throw std::runtime_error("usage: axis AXIS ZONE N s0 s1 t0 t1 r0 r1");
        int axis=std::stoi(argv[1]),zone=std::stoi(argv[2]),n=std::stoi(argv[3]);
        array<Q,6> q;
        for(int j=0;j<6;j++){q[j]=Q(argv[4+j]);q[j].canonicalize();}
        if((axis!=1&&axis!=2)||zone<0||zone>2||(n!=8&&n!=16&&n!=32&&n!=64)
          ||q[0]<1||q[1]>Q(16,5)||q[2]<1||q[3]>6||q[4]<0||q[5]>1
          ||q[0]>q[1]||q[2]>q[3]||q[4]>q[5]
          ||(zone==0&&q[5]>Q(1,4))||(zone==1&&(q[4]<Q(1,4)||q[5]>Q(3,4)))
          ||(zone==2&&q[4]<Q(3,4))) throw std::runtime_error("invalid inputs");
        Fields f;evaluate(axis,zone,n,q,f);
        std::cout<<"{";bool first=true;
        for(const auto& field:f){if(!first)std::cout<<","; first=false;std::cout<<"\""<<field.first<<"\":"<<field.second;}
        std::cout<<"}\n";return 0;
    }catch(const std::domain_error&e){std::cerr<<e.what()<<"\n";return 3;}
    catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
