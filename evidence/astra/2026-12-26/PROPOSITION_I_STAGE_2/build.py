"""Build only into an external output directory, with an explicit ISA."""
import subprocess, pathlib, re, os, sys, hashlib, json
HOME=pathlib.Path(__file__).resolve().parent
def build(out,isa):
    if isa not in ("avx2","native"):raise ValueError("ISA")
    out=pathlib.Path(out);out.mkdir(exist_ok=False)
    lib=out/"kernel.so"
    opts=["gcc","-O3","-std=c11","-Wall","-Wextra","-Werror","-fPIC","-shared",
          "-fno-fast-math","-ffp-contract=off","-fno-reciprocal-math","-fno-associative-math",
          "-mfpmath=sse","-march="+("x86-64-v3" if isa=="avx2" else "native"),
          str(HOME/"kernel.c"),"-o",str(lib),"-lm","-Wl,-z,defs"]
    subprocess.run(opts,check=True,timeout=120)
    asm=subprocess.check_output(["objdump","-d",str(lib)],text=True)
    # Match mnemonics, including all approximate reciprocal/rsqrt and x87 families.
    if re.search(r"\b(?:v?rcp[a-z0-9]*|v?rsqrt[a-z0-9]*|f(?:ld|st|add|sub|mul|div|sqrt|com|ucom|xch|sin|cos|patan|yl2x)[a-z0-9]*)\b",asm,re.I):
        raise RuntimeError("forbidden instruction")
    (out/"disassembly.txt").write_text(asm)
    (out/"BUILD.json").write_text(json.dumps({"argv":opts,"gcc":subprocess.check_output(["gcc","--version"],text=True),
        "isa":isa,"sha256":hashlib.sha256(lib.read_bytes()).hexdigest()},indent=2)+"\n")
    return lib
if __name__=="__main__":
    if len(sys.argv)!=3:raise SystemExit("build.py EXTERNAL_DIRECTORY avx2|native")
    build(sys.argv[1],sys.argv[2])
