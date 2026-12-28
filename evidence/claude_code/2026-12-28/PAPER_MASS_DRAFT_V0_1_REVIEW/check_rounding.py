"""Printed intervals of section 7 against the exact totals of record b0c51693. Run inside the repository."""
import json,subprocess
from fractions import Fraction as F
from decimal import Decimal,getcontext
getcontext().prec=40
P='evidence/codex/2026-12-28/MASS_THIN_OBLATE_T2/OUT/'
def get(n): return json.loads(subprocess.check_output(['git','show','b0c51693:'+P+n]))
fr=lambda x:F(x[0])*F(2)**x[1]
dec=lambda q:Decimal(q.numerator)/Decimal(q.denominator)
pr={'left':('-5.072813412099','-5.072813409514'),'right':('3.388128089474','3.388128092059')}
for s in pr:
    a=get('A_%s.json'%s); print(s,[k for k in a if k!='panels'], a['lambda'])
    tot=a['total']; lo,hi=map(fr,tot); print('  exact lower',dec(lo),'\n  exact upper',dec(hi))
    plo,phi=[F(x)/10**17 for x in pr[s]]
    print('  printed lower <= exact lower:',plo<=lo,'  printed upper >= exact upper:',phi>=hi)
