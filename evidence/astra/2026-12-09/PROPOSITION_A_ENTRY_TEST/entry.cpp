#include "integrand.hpp"
#include <iostream>
#include <iomanip>
#include <sys/resource.h>

using Clock=std::chrono::steady_clock;
double cpu(){timespec t;if(clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&t)!=0)throw std::runtime_error("cpu clock");return t.tv_sec+t.tv_nsec*1e-9;}
struct Limit{};
struct Timer {
    double c=cpu();Clock::time_point w=Clock::now();
    double elapsed()const{return std::chrono::duration<double>(Clock::now()-w).count();}
    void check()const{if(cpu()-c>=24 || elapsed()>=60)throw Limit();}
};
long rss(){rusage u{};getrusage(RUSAGE_SELF,&u);return u.ru_maxrss;}
struct Leaf{Panel panel;I M,area;bool fallback;};
struct Profile{long directions=0,rects=0,uniform=0,splits=0,fallback=0;double seconds=0;};
I direction(const Shape& a,const Panel& p,int d,Profile& prof,bool corner,int zone){
    prof.directions++;prof.rects++;
    I m=certify(a,p,d,0,0);
    if(positive(m))return m;
    Range span=d==0?p.theta:p.phi;
    I widthRad=PI*dyadic(1,span.d+(d==1));
    I rho=(zone==1?I(Q(5,8)):I(1))/(17*(corner?I(Q(96,5)):I(4)));
    if(mpfr_cmp(widthRad.h.x,rho.l.x)<=0){prof.uniform++;return I(a.cap);}
    I bound;
    for(int x:{-1,1})for(int y:{-1,1}){
        prof.rects++;I v=certify(a,p,d,x,y);
        if(!positive(v))return I(0);
        bound=I(std::max(bound.h,v.h),std::max(bound.h,v.h));
    }
    return bound;
}
void partition(const Shape& a,bool corner,int zone,const Timer& timer,std::vector<Leaf>& leaves,Profile& prof){
    std::vector<Panel> stack(1);
    while(!stack.empty()){
        timer.check();Panel p=stack.back();stack.pop_back();
        I mx=direction(a,p,0,prof,corner,zone),my=direction(a,p,1,prof,corner,zone);
        bool failx=!positive(mx),faily=!positive(my);
        I area=dyadic(1,p.theta.d+p.phi.d);
        if(!failx&&!faily){leaves.push_back({p,mx+my,area,false});continue;}
        int d=failx&&faily?(p.theta.d<=p.phi.d?0:1):(failx?0:1);
        Range rr=d==0?p.theta:p.phi;
        if(rr.d==12){leaves.push_back({p,I(0),area,true});prof.fallback++;continue;}
        prof.splits++;
        for(int k:{1,0}){
            Panel child=p;
            (d==0?child.theta:child.phi)=rr.child(k);
            stack.push_back(child);
        }
    }
}
struct Widths {I nodes,angle,pending;};
void printwidth(const Widths& x){
    std::cout<<"{\"nodes\":"<<x.nodes<<",\"angular\":"<<x.angle
             <<",\"cap\":[\"0\",\"0\"],\"unintegrated_range\":"<<x.pending<<"}";
}
int run(int axis,int corner,int zone,const Timer& timer){
    Shape a(axis,corner,zone);Profile prof;std::vector<Leaf> leaves;
    I combined(Q(-128),Q(128));Widths finalw{I(),I(),I(256)};int used=0;
    std::string status="UNRESOLVED",reason="degrees_exhausted";bool first=true;
    double cert_start=cpu();
    std::cout<<std::setprecision(12)<<"{\"axis\":"<<axis+1<<",\"corner\":"<<corner<<",\"radius\":\""
             <<(zone==0?"0":zone==1?"3/8":"1")<<"\",\"stages\":[";
    try{
        try {partition(a,corner,zone,timer,leaves,prof);}
        catch(const Limit&){prof.seconds=cpu()-cert_start;throw;}
        prof.seconds=cpu()-cert_start;
        for(int q:{6,10,14,16}){
            double stage_start=cpu();I sum,err,todo(1),coarse;long panels=0,nodes=0;bool stopped=false;
            try{
                timer.check();PointIntegral integ(a,q);
                for(const auto& leaf:leaves){
                    timer.check();
                    if(leaf.fallback){coarse=coarse+leaf.area*128;}
                    else{
                        const auto& ps=integ.polar(leaf.panel.theta);
                        const auto& az=integ.az(leaf.panel.phi);
                        I panel;
                        for(auto& p:ps){timer.check();panel=panel+integ.row(p,az);nodes+=q;}
                        sum=sum+leaf.area*panel;
                        err=err+leaf.area*leaf.M*dyadic(8,2*q);
                    }
                    todo=todo-leaf.area;panels++;
                }
            }catch(const Limit&){stopped=true;}
            if(!stopped && (mpfr_sgn(todo.l.x)!=0||mpfr_sgn(todo.h.x)!=0))throw std::runtime_error("panel areas");
            I pending=todo*128+coarse,radius=top(err+pending);
            I raw=sum+symmetric(radius);
            combined=meet(combined,raw);used=q;
            finalw={width(sum),2*top(err),2*top(pending)};
            if(!first)std::cout<<",";
            first=false;
            std::cout<<"{\"q\":"<<q<<",\"planned_panels\":"<<leaves.size()<<",\"completed_panels\":"<<panels
                     <<",\"nodes\":"<<nodes<<",\"complete\":"<<(stopped?"false":"true")
                     <<",\"raw\":"<<raw<<",\"intersection\":"<<combined<<",\"widths\":";printwidth(finalw);
            std::cout<<",\"cpu_s\":"<<cpu()-stage_start<<"}";std::cout.flush();
            if(stopped)throw Limit();
            if(strict_sign(combined)){status="DECIDED";reason="strict_H";break;}
        }
    }catch(const Limit&){reason=(timer.elapsed()>=60?"wall_limit":"cpu_limit");}
    std::cout<<"],\"status\":\""<<status<<"\",\"reason\":\""<<reason<<"\",\"H\":"<<combined
             <<",\"last_q\":"<<used<<",\"widths_last_raw\":";printwidth(finalw);
    std::cout<<",\"partition\":{\"directions\":"<<prof.directions<<",\"rectangles\":"<<prof.rects
             <<",\"uniform\":"<<prof.uniform<<",\"splits\":"<<prof.splits<<",\"fallback\":"<<prof.fallback
             <<",\"panels_found\":"<<leaves.size()<<",\"cpu_s\":"<<prof.seconds<<"},\"cpu_s\":"<<cpu()-timer.c
             <<",\"wall_s\":"<<timer.elapsed()<<",\"peak_rss_KiB\":"<<rss()<<"}\n";
    return 0;
}
int main(int argc,char**argv){
    try{
        Timer t;
        if(argc!=4)return 2;
        std::string i=argv[1],s=argv[2],r=argv[3];
        if((i!="1"&&i!="2")||(s!="0"&&s!="1")||(r!="0"&&r!="1"&&r!="2"))return 2;
        return run(i=="2",s=="1",std::stoi(r),t);
    }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 3;}
}
