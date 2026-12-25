"""Development only. Differentiate J'' using dual arithmetic, same angular bounds."""

from pathlib import Path
import json, subprocess, tempfile, sys
from fractions import Fraction as F
from verify_dev import load, boxes

dual = r"""
struct Dual{
    I x,u;
    Dual(const I& a):x(a),u(0){}
    Dual(const I& a,const I& b):x(a),u(b){}
};
Dual operator+(Dual a,Dual b){return {a.x+b.x,a.u+b.u};}
Dual operator-(Dual a,Dual b){return {a.x-b.x,a.u-b.u};}
Dual operator*(Dual a,Dual b){return {a.x*b.x,a.u*b.x+a.x*b.u};}
Dual inv(Dual a){I y=1/a.x;return {y,-sq(y)*a.u};}
Dual sqroot(Dual a){I y=sqrtI(a.x);return {y,a.u/(2*y)};}
"""
real = r"""
        Six ans{};
        for(int h=0;h<3;h++){
            Dual S(s,I(int(h==0))),T(t,I(int(h==1))),R(r,I(int(h==2)));
            Dual A=axis==1?S:T, B=axis==1?S*T:inv(S);
            Dual C(z.c), X(sq(z.s)*az.cj),Y(sq(z.s)*az.sk),one(I(1)),two(I(2));
            Dual D=(R-C)*(R-C)+A*A*X+B*B*Y;
            D.x=floor_at(D.x,Dfloor.l);
            Dual N=Dual(sq(z.c))+X*inv(A*A)+Y*inv(B*B);
            N.x=floor_at(N.x,normal_floor.l);
            Dual U=inv(sqroot(D*N)),v=(R-C)*inv(D),k=one-R*C;
            Dual g=k*U;
            g.x=meet(g.x,I(Q(0),Q(1)));
            auto f=values.at(g.x,3);
            Dual f1(-f[1],f[2]*g.u),f2(f[2],-f[3]*g.u);
            Dual a=(Dual(I(0))-C)*U-g*v;
            Dual b=two*C*U*v+g*(Dual(I(3))*v*v-inv(D));
            Dual E=k*(f2*a*a+f1*b)-two*C*f1*a;
            ans[h+3]=PI*z.s*E.u/2;
        }
        return ans;
"""
with tempfile.TemporaryDirectory() as tmp:
    src = Path("src/derivatives.hpp").read_text()
    i = src.index("        I c=z.c")
    src = src[:i] + real + src[src.index("    }\n\n    // Positive", i) :]
    src = src.replace("struct Derivatives", dual + "\nstruct Derivatives")
    path = Path(tmp)
    (path / "derivatives.hpp").write_text(src)
    (path / "entry.cpp").write_text(Path("src/entry.cpp").read_text())
    exe = str(path / "alt")
    subprocess.run(
        [
            "c++",
            "-Isrc",
            "-std=c++17",
            "-O2",
            "-fno-fast-math",
            str(path / "entry.cpp"),
            "-lgmpxx",
            "-lgmp",
            "-l:libmpfr.so.6",
            "-o",
            exe,
        ],
        check=True,
    )
    with open(sys.argv[1], "x") as fp:
        for row in load():
            if row["part"] != "E":
                continue
            idx = row["index"]
            res = subprocess.run(
                [exe, str(boxes[idx]["root"][0]), "10", *row["box"], "E_ONLY"],
                capture_output=True,
                text=True,
                timeout=30,
            )
            fp.write(json.dumps([idx, res.returncode, res.stdout, res.stderr]) + "\n")
            fp.flush()
            for k in ["e2_s", "e2_t", "e2_r"]:
                a, b = map(F, row["raw"][k])
                l, h = map(F, json.loads(res.stdout)["fields"][k])
                print(idx, k, float(l), float(h), "overlap", max(a, l) <= min(b, h))
