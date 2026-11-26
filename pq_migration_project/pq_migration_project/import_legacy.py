"""Adapt the HSM CSV into an assumed scenario, not a production assessment."""
import argparse
import csv
import json
from pathlib import Path
from inventory import FIELDS, validate

def convert(source):
    assets=[]; audit=[]
    with open(source,newline='',encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            alg=row['Algorithm']; bits=row['KeySize']
            if alg in ('AES','SHA-512'):
                audit.append(dict(source=row,action='Excluded from public-key model; requires separate symmetric/hash review'))
                continue
            mapped={'RSA':f'RSA-{bits}','ECDH':f'ECDH-P{bits}','ECDSA':f'ECDSA-P{bits}','Diffie-Hellman':f'DH-{bits}'}.get(alg)
            if mapped is None: raise ValueError(f'Unsupported source algorithm: {alg}')
            signing=alg=='ECDSA' or 'Signing' in row['Usage']
            a=dict(id=len(assets),type='PKI/HSM/code signing' if signing else 'Legacy thick client',proto='CUSTOM',alg=mapped,X=10.0,expo='internal',src=False,vendor=False,rt=0.0,kind='found' if signing else 'transit',c=8.0,crit=3,deps=[])
            assets.append(a)
            audit.append(dict(id=a['id'],source=row,action='Imported',assumptions={k:a[k] for k in ('type','proto','X','expo','src','vendor','rt','kind','c','crit','deps')}))
    return validate(assets),audit

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('--output',type=Path,default=Path(__file__).parent/'dataset/legacy_scenario.csv')
    args=p.parse_args()
    try: assets,audit=convert(args.source)
    except (ValueError,KeyError,OSError) as e: p.error(str(e))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader()
        w.writerows({k:(';'.join(map(str,a[k])) if k=='deps' else a[k]) for k in FIELDS} for a in assets)
    args.output.with_suffix('.assumptions.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(f'Imported {len(assets)} public-key records. Review assumptions JSON before using this scenario.')

if __name__=='__main__': main()
