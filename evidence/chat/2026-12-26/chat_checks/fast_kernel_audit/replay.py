import sys,ctypes,json,sqlite3,time
sys.path.insert(0,'/home/claude/k1/base'); sys.path.insert(0,'/home/claude/k1/run')
import flint; flint.ctx.prec=128
import grid,register,compare
A=flint.arb
lib=ctypes.CDLL('/home/claude/k1/rep/librep.so')
lib.p_eval.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_char_p,ctypes.POINTER(ctypes.c_char),ctypes.c_size_t]
Q=[24,20,16,16,16]
tabs=register.design('/home/claude/k1/base/cover.json')
N={q:" ".join(compare.ball(x) for i in range(q) for x in A.legendre_p_root(q,i,weight=True)) for q in set(Q)}
buf=ctypes.create_string_buffer(2**20)
def one(key):
    t=tabs[key[0]]; p=grid.node(t,key); c=2*key[4]+1==t["rows"][key[1]][3]
    s=" ".join(compare.ball(x) for x in p)+" "+N[Q[key[0]]]
    r=lib.p_eval(key[0],int(c),s.encode(),buf,len(buf))
    if r: raise RuntimeError((key,buf.value))
    *n,tr=buf.value.decode().split(); return list(map(int,n)),tr
