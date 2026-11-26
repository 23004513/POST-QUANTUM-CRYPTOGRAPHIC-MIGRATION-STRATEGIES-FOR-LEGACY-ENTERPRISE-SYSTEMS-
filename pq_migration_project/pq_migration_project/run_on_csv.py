"""Validate and plan one CSV estate."""
import argparse
import json
import math
from pathlib import Path
from inventory import load
from sim import prepare, run, METHODS

def clean(value):
    if isinstance(value,float) and not math.isfinite(value): return None
    if isinstance(value,dict): return {k:clean(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [clean(v) for v in value]
    return value

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path',nargs='?',type=Path,default=Path(__file__).parent/'dataset/demo_estate_seed7.csv')
    p.add_argument('capacity',nargs='?',type=float)
    p.add_argument('--seed',type=int)
    p.add_argument('--horizon',type=int,default=120)
    p.add_argument('--z',type=float,default=12)
    p.add_argument('--json',type=Path)
    args=p.parse_args()
    try:
        assets=prepare(load(args.path,args.seed),args.z)
        cap=args.capacity if args.capacity is not None else 60*len(assets)/400
        results={m:run(assets,m,C=cap,per=15*max(1,len(assets)/1600),H=args.horizon,Z=args.z) for m,_ in METHODS}
    except (ValueError,OSError) as e: p.error(str(e))
    print(f'Validated assets: {len(assets)} | capacity: {cap:g} person-weeks/month')
    print('Simulation only: scores, costs and protection gains are assumptions.')
    for m,label in METHODS:
        r=results[m]
        finish=r['allmo'] if math.isfinite(r['allmo']) else 'not reached'
        print(f"{label}: effort={r['cost']:.1f}, completed={r['completed']}, unfinished={r['unfinished']}, finish={finish}, observed misses={r['miss']}")
    r=results['full']
    print(f"Already at risk: {r['already_at_risk']}; unresolved future deadlines: {r['unresolved_deadlines']}")
    for a in sorted(assets,key=lambda a:-a['qes'])[:10]:
        print(f"  {a['id']:>5} {a['alg']:<12} QES={a['qes']:.1f} {a['sel']} completion={r['done'].get(a['id'],'not reached')}")
    if args.json:
        args.json.parent.mkdir(parents=True,exist_ok=True)
        args.json.write_text(json.dumps(clean(dict(assets=assets,results=results)),indent=2,allow_nan=False),encoding='utf-8')

if __name__=='__main__': main()
