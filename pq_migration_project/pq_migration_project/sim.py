import numpy as np, json, math
from collections import defaultdict

TYPES = {
 # name: (weight, proto, algs, X_range, exposure, p_src, p_vendor, rt, kind)
 'Public web/API':        (0.14,'TLS',   ['RSA-2048','ECDSA-P256','ECDH-P256'],(0,3),  'internet',0.60,0.80,0.05,'transit'),
 'Internal microservice': (0.18,'TLS',   ['ECDH-P256','RSA-2048'],             (1,7),  'internal',0.80,0.90,0.10,'transit'),
 'Relational DB/store':   (0.14,'DBNET', ['RSA-2048','ECDH-P256','DH-2048'],   (7,25), 'internal',0.20,0.70,0.00,'data'),
 'Mainframe/batch':       (0.07,'CUSTOM',['RSA-2048','DH-2048'],               (7,25), 'internal',0.10,0.40,0.10,'data'),
 'Message bus':           (0.08,'TLS',   ['RSA-2048','ECDH-P256'],             (1,7),  'internal',0.50,0.80,0.30,'transit'),
 'OT/SCADA':              (0.06,'CUSTOM',['RSA-2048','ECDSA-P256','DH-2048'],  (10,25),'internal',0.05,0.20,0.90,'transit'),
 'File transfer/B2B':     (0.08,'TLS',   ['RSA-2048','DH-2048','ECDSA-P256'],  (3,15), 'partner', 0.30,0.70,0.05,'data'),
 'VPN/remote access':     (0.07,'IPSEC', ['RSA-2048','DH-2048','ECDH-P256'],   (3,10), 'internet',0.05,0.80,0.20,'transit'),
 'PKI/HSM/code signing':  (0.06,'CUSTOM',['RSA-3072','RSA-2048','ECDSA-P256'], (10,25),'internal',0.20,0.50,0.05,'found'),
 'Legacy thick client':   (0.12,'TLS',   ['RSA-2048','DH-2048'],               (1,10), 'internal',0.25,0.30,0.10,'transit'),
}
TN = list(TYPES)
ALGO_URG = {'ECDH-P256':1.0,'ECDSA-P256':1.0,'ECDSA-P384':1.0,'RSA-1024':1.0,'RSA-2048':0.9,'DH-2048':0.9,'RSA-3072':0.8,'RSA-4096':0.8}
EXPO = {'internet':1.0,'partner':0.7,'internal':0.35}
# strategies: gain g, lead time (yr), intrusive, latency penalty
STRAT = {'S1':dict(g=0.95,lat=0.10,intr=1),'S2':dict(g=0.80,lat=0.30,intr=0),
         'S3':dict(g=0.75,lat=0.50,intr=0),'S4':dict(g=0.85,lat=0.05,intr=0),
         'REP':dict(g=0.95,lat=0.10,intr=1)}
W = dict(M=.35,S=.20,E=.20,A=.15,C=.10)
Z_BASE=12.0
COSTK=1.0

def gen(seed,N=400):
    r=np.random.default_rng(seed)
    p=np.array([TYPES[t][0] for t in TN]); p/=p.sum()
    A=[]
    for i in range(N):
        t=TN[r.choice(len(TN),p=p)]; w,proto,algs,xr,ex,ps,pv,rt,kind=TYPES[t]
        x=float(np.round(r.uniform(*xr),1))
        c=float(np.clip(r.lognormal(math.log(8),0.55),3,40))
        A.append(dict(id=i,type=t,proto=proto,alg=algs[r.integers(len(algs))],X=x,expo=ex,
            src=bool(r.random()<ps),vendor=bool(r.random()<pv),rt=float(np.clip(rt+r.normal(0,0.05),0,1)),
            kind=kind,c=c,crit=int(r.integers(1,6)),deps=[]))
    found=[a['id'] for a in A if a['kind']=='found']
    for a in A:
        d=set()
        if a['kind']!='found':
            u=r.random()
            if found and u<0.55: d.add(int(r.choice(found)))
            if found and u<0.15: d.add(int(r.choice(found)))
            if a['id']>0 and r.random()<0.20:
                j=int(r.integers(0,a['id']))
                if A[j]['kind']!='found': d.add(j)
        elif r.random()<0.3:
            prev=[f for f in found if f<a['id']]
            if prev: d.add(int(r.choice(prev)))
        a['deps']=sorted(d)
    nd=defaultdict(int)
    for a in A:
        for d in a['deps']: nd[d]+=1
    for a in A: a['ndep']=nd[a['id']]
    return A

def strat_opts(a):
    """feasible strategies -> (cost pw, lead yr)"""
    o={}
    c=a['c']
    if a['src'] or a['vendor']:
        o['S1']=(c*(1.0 if a['src'] else 1.4), 1.5 if a['src'] else 2.5)
    # Wrapping traffic does not remediate an obsolete RSA-1024 key itself.
    if a['alg']=='RSA-1024':
        return o or {'REP':(3.0*c,4.0)}
    signing = a['kind']=='found' or a['alg'].startswith('ECDSA')
    if a['proto'] in ('TLS',) and a['type']!='OT/SCADA' and not signing:
        o['S2']=(COSTK*(0.35*c+2), 0.4)
    if a['rt']<=0.9 and a['kind']=='transit' and not signing:
        o['S3']=(COSTK*(0.5*c+4), 0.6)
    if a['kind']=='data' and not signing:
        o['S4']=(COSTK*(0.4*c+3), 0.7)
    if not o: o['REP']=(3.0*c,4.0)
    return o

def utility(a,s,cost):
    p=STRAT[s]
    return p['g']/(0.1*cost+0.5*p['intr']+p['lat']*(0.5+a['rt']))

def baseline_choice(a):
    o=strat_opts(a)
    if 'S1' in o: return 'S1',o['S1']
    return 'REP',(3.0*a['c'],4.0)

def best_choice(a):
    o=strat_opts(a)
    s=max(o,key=lambda k:utility(a,k,o[k][0]))
    return s,o[s]

def qes(a,Y,Z=Z_BASE):
    M=float(np.clip(0.5+(a['X']+Y-Z)/20,0,1))
    S=min(a['X']/25,1.0)
    E=EXPO[a['expo']]; Aa=ALGO_URG[a['alg']]; C=a['crit']/5
    return 100*(W['M']*M+W['S']*S+W['E']*E+W['A']*Aa+W['C']*C)

def prepare(A,Z=Z_BASE):
    from inventory import validate
    validate(A)
    if not math.isfinite(Z) or Z<=0: raise ValueError('Z must be positive and finite')
    for a in A:
        s,(cost,lead)=best_choice(a)
        a['sel']=s; a['sel_cost']=cost; a['sel_lead']=lead
        a['qes']=qes(a,lead,Z)
        b,(bc,bl)=baseline_choice(a)
        a['base']=b; a['base_cost']=bc; a['base_lead']=bl
        a['D']=Z-a['X']
    return A

def run(A,method,C=60.0,per=15.0,H=120,Z=Z_BASE,tau=25.0):
    if method not in dict(METHODS): raise ValueError('Unknown scheduling method')
    if any(not math.isfinite(v) or v<=0 for v in (C,per,Z)):
        raise ValueError('Capacity, per-asset capacity and Z must be positive and finite')
    if not isinstance(H,int) or H<1: raise ValueError('H must be a positive integer')
    if not math.isfinite(tau): raise ValueError('tau must be finite')
    prepare(A,Z)
    n=len(A)
    full_strat = method in ('full','abB')
    qes_order = method in ('full','abA')
    cost={};g={};strat={};lead={}
    for a in A:
        if full_strat: strat[a['id']]=a['sel']; cost[a['id']]=a['sel_cost']
        else: strat[a['id']]=a['base']; cost[a['id']]=a['base_cost']
        g[a['id']]=STRAT[strat[a['id']]]['g']
        lead[a['id']]=math.ceil(12*a['sel_lead' if full_strat else 'base_lead'])
    def prio(a):
        i=a['id']
        if qes_order:
            p=a['qes']*(1+0.08*a['ndep'])/math.sqrt(cost[i])
            if a['qes']<tau: p*=0.05  # defer low-risk assets to the final wave
            return p
        if method=='b2': return (a['crit'],-i)
        return -i
    order=sorted(A,key=prio,reverse=True)
    rem={a['id']:cost[a['id']] for a in A}
    done={}; started={}; effort_used=0.0; monthly_effort=[]
    for t in range(H):
        cap=C
        for a in order:
            i=a['id']
            if i in done: continue
            if any(d not in done or done[d]>t for d in a['deps']): continue
            al=min(rem[i],per,cap)
            if al<=0: continue
            started.setdefault(i,t)
            rem[i]-=al; cap-=al
            effort_used+=al
            if rem[i]<=1e-9: done[i]=max(t+1,started[i]+lead[i])
            if cap<=1e-9: break
        monthly_effort.append(C-cap)
    done={i:t for i,t in done.items() if t<=H}
    T={a['id']:(done[a['id']]/12 if a['id'] in done else math.inf) for a in A}
    tot=sum(a['qes'] for a in A)
    curve=[]
    for t in range(H+1):
        s=sum(a['qes']*(1-g[a['id']]*(1 if (a['id'] in done and done[a['id']]<=t) else 0)) for a in A)
        curve.append(s/tot)
    miss=sum(1 for a in A if 0<a['D']<=H/12 and T[a['id']]>a['D'])
    avoid=sum(1 for a in A if a['D']>0)
    thr=lambda q: next((t for t,v in enumerate(curve) if v<=q),math.inf)
    top=sorted(A,key=lambda a:-a['qes'])[:max(1,math.ceil(len(A)/4))]
    tt=sorted(T[a['id']]*12 for a in top)
    t90=tt[math.ceil(0.9*len(tt))-1]
    return dict(curve=curve,miss=miss,avoidable=avoid,cost=sum(cost[a['id']] for a in A),
        code=sum(1 for a in A if strat[a['id']] in ('S1','REP')),
        t50=thr(0.5),t20=thr(0.2),t90top=t90,allmo=max([done.get(a['id'],math.inf) for a in A]),
        completed=len(done),unfinished=n-len(done),effort_used=effort_used,
        started=started,monthly_effort=monthly_effort,
        already_at_risk=sum(a['D']<=0 for a in A),
        unresolved_deadlines=sum(a['D']>H/12 and a['id'] not in done for a in A),
        strat=strat,done=done,T=T)

METHODS=[('b1','Inventory-order native/replace (B1)'),('b2','Criticality-first native/replace (B2)'),
         ('abA','QES order + native/replace (A1)'),('abB','Strategy select + inventory order (A2)'),('full','Proposed (full)')]
