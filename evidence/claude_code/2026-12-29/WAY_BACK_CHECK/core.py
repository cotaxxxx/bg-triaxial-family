"""球への帰り道：第一段の自分の計算。y = e^u の台形則。浮動小数の補助であり、証明ではない。"""
import numpy as np
U=np.arange(-46,46.01,.1); Y=np.exp(U); H=.1
def A(a,i,p,K=False):
    """a = log l。Q_p(l_i; l) = (d/2)∫(1+y)^{-p}Π_j(1+ρ_j y)^{-1/2}dy。K なら K_ij = -∂A_i/∂a_j も返す（j = i は ρ = 1 の値）。"""
    a=np.asarray(a,float); d=len(a); lr=2*(a-a[i])[:,None]+U          # log(ρ_j y)
    g=d/2*H*np.exp(U-p*np.logaddexp(0,U)-.5*np.logaddexp(0,lr).sum(0))
    if not K: return g.sum()
    return g.sum(),(g*np.exp(lr-np.logaddexp(0,lr))).sum(1)
def P(a): return np.array([A(a,i,1.) for i in range(len(a))])/len(a)
def V(a): return P(-np.asarray(a,float))-P(a)                        # a' = -∇Φ
def dA(a,i,p,v=None):
    """流れに沿う A_i の微分と、K_ii。"""
    v=V(a) if v is None else v; q,k=A(a,i,p,True); return (k*(v[i]-v)).sum(),k,q,v
def solve_len(rest_short,rest_long,p,c):
    pass
