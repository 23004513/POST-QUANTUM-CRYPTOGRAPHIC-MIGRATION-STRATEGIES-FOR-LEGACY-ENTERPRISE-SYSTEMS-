"""Strict planner inventory parsing; rejects ambiguous multi-estate input."""
import csv
import math
from collections import Counter, deque

FIELDS = ['id','type','proto','alg','X','expo','src','vendor','rt','kind','c','crit','deps']

def validate(assets):
    from sim import ALGO_URG, EXPO, TYPES
    if not assets:
        raise ValueError('Inventory must contain at least one asset')
    ids = [a['id'] for a in assets]
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate asset IDs; select one seed for multi-estate CSVs')
    known = set(ids)
    children = {i: [] for i in ids}
    incoming = {}
    for a in assets:
        i = a['id']
        if type(i) is not int or i < 0: raise ValueError('IDs must be nonnegative integers')
        for key, choices in [('type',TYPES),('alg',ALGO_URG),('expo',EXPO),
                             ('proto',('TLS','DBNET','CUSTOM','IPSEC')),('kind',('data','transit','found'))]:
            if a[key] not in choices: raise ValueError(f'Asset {i}: unsupported {key}: {a[key]}')
        if type(a['src']) is not bool or type(a['vendor']) is not bool:
            raise ValueError(f'Asset {i}: src/vendor must be booleans')
        for k in ('X','rt','c'):
            if not math.isfinite(a[k]): raise ValueError(f'Asset {i}: {k} must be finite')
        if a['X']<0 or a['c']<=0 or not 0<=a['rt']<=1 or type(a['crit']) is not int or not 1<=a['crit']<=5:
            raise ValueError(f'Asset {i}: require X>=0, c>0, rt in [0,1], crit in [1,5]')
        if len(a['deps']) != len(set(a['deps'])): raise ValueError(f'Asset {i}: duplicate dependency')
        for d in a['deps']:
            if d not in known or d==i: raise ValueError(f'Asset {i}: missing/self dependency {d}')
            children[d].append(i)
        incoming[i] = len(a['deps'])
    ready = deque(i for i,n in incoming.items() if n==0)
    visited = 0
    while ready:
        visited += 1
        for child in children[ready.popleft()]:
            incoming[child] -= 1
            if incoming[child]==0: ready.append(child)
    if visited != len(assets): raise ValueError('Dependency cycle detected')
    counts = Counter(d for a in assets for d in a['deps'])
    for a in assets: a['ndep'] = counts[a['id']]
    return assets

def boolean(value):
    v = value.strip().lower()
    if v not in ('true','false','1','0'): raise ValueError(f'Invalid boolean: {value!r}')
    return v in ('true','1')

def load(path, seed=None):
    assets = []
    with open(path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        missing = set(FIELDS)-set(reader.fieldnames or [])
        if missing: raise ValueError(f'Missing columns: {sorted(missing)}')
        if seed is not None and 'seed' not in reader.fieldnames:
            raise ValueError('--seed requires a seed column')
        for line, r in enumerate(reader,2):
            try:
                if seed is not None and int(r['seed'])!=seed: continue
                a = {k:r[k] for k in FIELDS}
                for k in ('id','crit'): a[k]=int(a[k])
                for k in ('X','rt','c'): a[k]=float(a[k])
                for k in ('src','vendor'): a[k]=boolean(a[k])
                a['deps']=[int(d) for d in a['deps'].split(';') if d.strip()]
                assets.append(a)
            except (ValueError,TypeError,AttributeError) as e:
                raise ValueError(f'CSV line {line}: {e}') from e
    return validate(assets)
