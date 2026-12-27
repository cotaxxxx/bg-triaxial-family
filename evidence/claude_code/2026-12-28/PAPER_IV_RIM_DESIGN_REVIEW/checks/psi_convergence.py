import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from global_rule_nodes import Kg
import numpy as np, own_rim as rim
b=1.5
for nm in (60,70,80,100,140,200): print(nm,"design (8)",Kg(np.cos(2*b),.3125,6.,nm,700),"own",rim.parts(b,.3125,6.,nm,1400)[3]/np.sin(2*b))
