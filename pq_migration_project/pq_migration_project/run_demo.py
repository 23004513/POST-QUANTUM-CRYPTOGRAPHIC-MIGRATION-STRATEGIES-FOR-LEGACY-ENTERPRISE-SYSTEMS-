"""the proposed framework demo: plan a post-quantum migration for a synthetic legacy enterprise estate.
Usage: python run_demo.py   (needs numpy; run figs.py additionally for charts, needs matplotlib)"""
import numpy as np
from collections import Counter
import sim
from sim import gen, prepare, run, METHODS, TN

def tier(q): return 'Critical' if q>=65 else 'High' if q>=50 else 'Moderate' if q>=35 else 'Low'
A=prepare(gen(7)); r=run(A,'full')
tc=Counter(tier(a['qes']) for a in A); sel=Counter(a['sel'] for a in A)
print('='*66); print(' Post-Quantum Cryptographic Migration Planner (demo estate, seed 7)'); print('='*66)
print(f"Assets generated      : {len(A)}")
print(f"Public-key families    : {sorted(set(a['alg'] for a in A))}")
print(f"Risk tiers             : " + ', '.join(f'{k} {tc[k]}' for k in ['Critical','High','Moderate','Low']))
print(f"Strategies selected    : " + ', '.join(f'{k} {sel[k]}' for k in ['S1','S2','S3','S4','REP']))
print(f"Plan effort            : {r['cost']:.0f} person-weeks | finish month (inf = not reached) {r['allmo']}")
print('\nTop 10 prioritised assets')
print(f"{'ID':<5}{'TYPE':<24}{'ALGORITHM':<13}{'X(y)':>5}{'QES':>7}  {'STRAT':<6}{'DONE(mo)':>8}")
for a in sorted(A,key=lambda a:-a['qes'])[:10]:
    print(f"{a['id']:<5}{a['type']:<24}{a['alg']:<13}{a['X']:>5.1f}{a['qes']:>7.1f}  {a['sel']:<6}{r['done'].get(a['id'],'pending'):>8}")
print('\nComparison over 20 synthetic estates (mean +/- sd)')
print(f"{'PLAN':<40}{'misses':>14}{'effort(pw)':>16}{'code chg':>10}{'all done(mo)':>14}")
res={m:[run(prepare(gen(s)),m) for s in range(20)] for m,_ in METHODS}
for m,n in METHODS:
    g=lambda k:(np.mean([x[k] for x in res[m]]),np.std([x[k] for x in res[m]]) if all(np.isfinite(x[k]) for x in res[m]) else float('nan'))
    print(f"{n:<40}{g('miss')[0]:>8.1f}+/-{g('miss')[1]:<4.1f}{g('cost')[0]:>10.0f}+/-{g('cost')[1]:<4.0f}{g('code')[0]:>8.1f}{g('allmo')[0]:>12.1f}")
