"""Scale test: Proposed framework vs baselines on large synthetic estates (capacity scaled with size)."""
import time, csv, numpy as np
import sim
from sim import gen, prepare, run, METHODS
from pathlib import Path
DATA=Path(__file__).resolve().parent/'dataset'
DATA.mkdir(exist_ok=True)
rows=[]
print(f"{'N':>7} {'seeds':>5} | {'plan':<34}{'misses':>9}{'avoid':>7}{'effort(pw)':>12}{'code chg':>9}{'done(mo)':>9} | gen+plan time")
for N,seeds in [(400,5),(2000,3),(10000,2),(50000,1)]:
    cap=60.0*N/400; per=15.0*max(1,N/400/4)
    t0=time.time(); res={m:[] for m,_ in METHODS}; tm=0
    for sd in range(seeds):
        A=prepare(gen(100+sd,N))
        for m,_ in METHODS:
            t=time.time(); res[m].append(run(A,m,C=cap,per=per,H=120)); tm+=time.time()-t
    for m,n in METHODS:
        g=lambda k:np.mean([x[k] for x in res[m]])
        print(f"{N:>7} {seeds:>5} | {n:<34}{g('miss'):>9.0f}{g('avoidable'):>7.0f}{g('cost'):>12.0f}{g('code'):>9.0f}{g('allmo'):>9.0f} |", f"{time.time()-t0:.0f}s" if m=='full' else '')
        rows.append([N,seeds,n,g('miss'),g('avoidable'),g('cost'),g('code'),g('allmo')])
    if N==10000:
        A=prepare(gen(100,N))
        with open(DATA/'large_estate_10000.csv','w',newline='') as f:
            cols=['id','type','proto','alg','X','expo','src','vendor','rt','kind','c','crit','deps','qes','sel','sel_cost','sel_lead','D']
            w=csv.writer(f); w.writerow(cols)
            for a in A: w.writerow([(';'.join(map(str,a[k])) if k=='deps' else (round(a[k],2) if isinstance(a[k],float) else a[k])) for k in cols])
with open(DATA/'scale_test_results.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['N','seeds','plan','avoidable_misses','avoidable_assets','effort_pw','code_changes','months_to_finish']); w.writerows(rows)
