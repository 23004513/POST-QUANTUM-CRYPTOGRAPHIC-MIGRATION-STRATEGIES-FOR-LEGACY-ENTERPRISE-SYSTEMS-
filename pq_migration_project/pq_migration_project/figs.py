import numpy as np, json, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import sim
from run_on_csv import clean
from sim import *
from collections import Counter
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':7,'axes.linewidth':0.6,
  'axes.titlesize':7.5,'axes.labelsize':7,'legend.fontsize':6,'xtick.labelsize':6.5,'ytick.labelsize':6.5,
  'savefig.dpi':300,'axes.spines.top':False,'axes.spines.right':False})
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=str(ROOT/'figs')+'/'
Path(OUT).mkdir(exist_ok=True)
COL={'b1':'#9e9e9e','b2':'#6b8fb5','abA':'#d9a441','abB':'#6aa56a','full':'#c0392b'}
LAB=dict(METHODS)
NS=20
# ---------- main experiment ----------
sim.COSTK=1.0
runs={m:[] for m,_ in METHODS}
for sd in range(NS):
    A=prepare(gen(sd))
    for m,_ in METHODS: runs[m].append(run(A,m))
summary={}
for m,_ in METHODS:
    R=runs[m]; d={}
    for k in ['miss','avoidable','cost','code','t50','t20','t90top','allmo']:
        d[k]=(float(np.mean([r[k] for r in R])),float(np.std([r[k] for r in R]) if all(np.isfinite(r[k]) for r in R) else float('nan')))
    summary[m]=d
# ---------- sensitivity ----------
sens={'C':{},'K':{},'Z':{}}
for C in [30,45,60,90,120]:
    for m in ['b2','full']:
        v=[]
        for sd in range(NS):
            A=prepare(gen(sd)); v.append(run(A,m,C=C)['miss'])
        sens['C'][(m,C)]=(float(np.mean(v)),float(np.std(v)))
for K in [0.5,1.0,2.0,3.0,4.0]:
    sim.COSTK=K
    for m in ['b2','full']:
        v=[];c=[]
        for sd in range(NS):
            A=prepare(gen(sd)); r=run(A,m); v.append(r['miss']); c.append(r['cost'])
        sens['K'][(m,K)]=(float(np.mean(v)),float(np.std(v)),float(np.mean(c)))
sim.COSTK=1.0
for Z in [8,12,16]:
    for m in ['b2','full']:
        v=[];av=[]
        for sd in range(NS):
            A=prepare(gen(sd),Z=Z); r=run(A,m,Z=Z); v.append(r['miss']); av.append(r['avoidable'])
        sens['Z'][(m,Z)]=(float(np.mean(v)),float(np.std(v)),float(np.mean(av)))
json.dump(clean(dict(summary=summary,
   sens={k:{str(kk):vv for kk,vv in v.items()} for k,v in sens.items()})),open(ROOT/'results.json','w'),indent=1,allow_nan=False)

# demo inventory
DS=7
A0=prepare(gen(DS)); R0={m:run(A0,m) for m,_ in METHODS}
tiers=lambda q:'Critical' if q>=65 else 'High' if q>=50 else 'Moderate' if q>=35 else 'Low'
tc=Counter(tiers(a['qes']) for a in A0)
print('tiers',tc)
# ---------- Fig 2 census + QES ----------
fig,ax=plt.subplots(1,2,figsize=(3.45,1.9),gridspec_kw={'width_ratios':[1,1.15]})
cnt=Counter(a['alg'] for a in A0); ks=sorted(cnt,key=lambda k:-cnt[k])
ax[0].barh(ks[::-1],[cnt[k] for k in ks[::-1]],color='#4a6fa5',height=0.6)
for i,k in enumerate(ks[::-1]): ax[0].text(cnt[k]+2,i,str(cnt[k]),va='center',fontsize=6)
ax[0].set_xlabel('Assets (count)'); ax[0].set_title('(a) Public-key census',pad=3)
ax[0].set_xlim(0,max(cnt.values())*1.2)
q=[a['qes'] for a in A0]
bins=np.arange(10,95,5)
cols=[]
for b in bins[:-1]:
    t=tiers(b+2.5); cols.append({'Critical':'#c0392b','High':'#e67e22','Moderate':'#f1c40f','Low':'#7fb77e'}[t])
h,_=np.histogram(q,bins)
ax[1].bar(bins[:-1]+2.5,h,width=4.4,color=cols)
ax[1].set_xlabel('Quantum exposure score (QES)'); ax[1].set_ylabel('Assets'); ax[1].set_title('(b) QES distribution',pad=3)
import matplotlib.patches as mp
ax[1].legend(handles=[mp.Patch(color=c,label=f'{t} ({tc[t]})') for t,c in [('Critical','#c0392b'),('High','#e67e22'),('Moderate','#f1c40f'),('Low','#7fb77e')]],frameon=False,loc='upper right',fontsize=5.5)
plt.tight_layout(pad=0.4); plt.savefig(OUT+'fig2.png'); plt.close()
# ---------- Fig 3 strategy mix by type ----------
fig,ax=plt.subplots(figsize=(3.45,2.3))
types=TN; S=['S1','S2','S3','S4']
mix=np.array([[sum(1 for a in A0 if a['type']==t and a['sel']==s) for s in S]+[sum(1 for a in A0 if a['type']==t and a['sel']=='REP')] for t in types],float)
tot=mix.sum(1,keepdims=True); tot[tot==0]=1; pct=100*mix/tot
left=np.zeros(len(types))
names={'S1':'S1 native upgrade','S2':'S2 hybrid TLS gateway','S3':'S3 PQ tunnel','S4':'S4 envelope re-wrap','REP':'Replace'}
cc={'S1':'#c0392b','S2':'#2e86ab','S3':'#7d5ba6','S4':'#3f9c6b','REP':'#555555'}
for j,s in enumerate(S+['REP']):
    ax.barh(types[::-1],pct[::-1,j],left=left[::-1] if False else None) if False else None
y=np.arange(len(types))[::-1]
for j,s in enumerate(S+['REP']):
    ax.barh(y,pct[:,j],left=left,color=cc[s],height=0.65,label=names[s]); left+=pct[:,j]
ax.set_yticks(y); ax.set_yticklabels(types,fontsize=6); ax.set_xlabel('Share of assets (%)'); ax.set_xlim(0,100)
ax.legend(frameon=False,ncol=3,loc='upper center',bbox_to_anchor=(0.35,-0.2),fontsize=5.5)
plt.tight_layout(pad=0.4); plt.savefig(OUT+'fig3.png'); plt.close()
# ---------- Fig 4 residual exposure ----------
fig,ax=plt.subplots(figsize=(3.45,2.3))
x=np.arange(121)
for m,_ in METHODS:
    c=np.array([r['curve'] for r in runs[m]]); mu=c.mean(0); sd=c.std(0)
    ax.plot(x,mu,color=COL[m],lw=1.3 if m=='full' else 0.9,label=LAB[m])
    ax.fill_between(x,mu-sd,mu+sd,color=COL[m],alpha=0.15,lw=0)
ax.set_xlim(0,100); ax.set_ylim(0,1.02); ax.set_xlabel('Months since programme start'); ax.set_ylabel('Residual exposure R(t)')
ax.grid(alpha=0.25,lw=0.4); ax.legend(frameon=False,fontsize=5.5,loc='upper right')
plt.tight_layout(pad=0.4); plt.savefig(OUT+'fig4.png'); plt.close()
# ---------- Fig 5 handshake ----------
KEM={'X25519':(32,32),'X25519+ML-KEM-768':(1216,1120),'ML-KEM-768':(1184,1088)}
AUTH={'ECDSA-P256':1000,'RSA-2048':1960,'ML-DSA-44':10484,'ML-DSA-65':14431}
CFG=[('Classical\nECDSA','X25519','ECDSA-P256'),('Classical\nRSA','X25519','RSA-2048'),
     ('Hybrid KEM\n+ECDSA','X25519+ML-KEM-768','ECDSA-P256'),('Hybrid KEM\n+ML-DSA-44','X25519+ML-KEM-768','ML-DSA-44'),
     ('ML-KEM+\nML-DSA-65','ML-KEM-768','ML-DSA-65')]
CH,SH=250,150
fl=[]
for n,k,a in CFG:
    cf=CH+KEM[k][0]; sf=SH+KEM[k][1]+AUTH[a]; fl.append((n,cf,sf,KEM[k][0]+KEM[k][1],AUTH[a]))
fig,ax=plt.subplots(2,1,figsize=(3.45,3.9))
xs=np.arange(len(CFG))
ax[0].bar(xs,[f[3] for f in fl],color='#2e86ab',width=0.6,label='Key-exchange shares')
ax[0].bar(xs,[f[4] for f in fl],bottom=[f[3] for f in fl],color='#c0392b',width=0.6,label='Certificate chain + CertificateVerify')
ax[0].set_xticks(xs); ax[0].set_xticklabels([f[0] for f in fl],fontsize=5.5); ax[0].set_ylabel('Bytes on wire')
ax[0].set_title('(a) Cryptographic payload per full handshake',pad=3); ax[0].legend(frameon=False,fontsize=5.5,loc='upper left')
PROF=[('Data-centre LAN',0.5,10000),('Enterprise WAN',40,100),('Constrained OT link',120,1)]
def hs(cf,sf,rtt,mbps):
    cum=0;r=0
    while cum<sf: cum+=14600*(2**r); r+=1
    extra=r-1
    return rtt*(1+extra)+(cf+sf)*8/(mbps*1e3)
base={p:hs(fl[0][1],fl[0][2],p_[1],p_[2]) for p,p_ in zip(range(3),PROF)}
w=0.16; hsres={}
for j,(n,cf,sf,_,_) in enumerate(fl):
    d=[hs(cf,sf,P[1],P[2])-base[i] for i,P in enumerate(PROF)]
    hsres[n.replace('\n',' ')]=d
    ax[1].bar(np.arange(3)+(j-2)*w,d,width=w,label=n.replace('\n',' '),color=['#9e9e9e','#6b8fb5','#d9a441','#6aa56a','#c0392b'][j])
ax[1].set_yscale('symlog',linthresh=1); ax[1].set_xticks(range(3)); ax[1].set_xticklabels([p[0] for p in PROF],fontsize=6)
ax[1].set_ylabel('Added handshake time (ms)'); ax[1].set_title('(b) Latency added relative to classical ECDSA',pad=3)
ax[1].legend(frameon=False,fontsize=5,ncol=2,loc='upper left')
plt.tight_layout(pad=0.5,h_pad=1.0); plt.savefig(OUT+'fig5.png'); plt.close()
json.dump(dict(flights=fl,hs={k:v for k,v in hsres.items()},base=base),open(ROOT/'hs.json','w'))
# ---------- Fig 6 sensitivity ----------
fig,ax=plt.subplots(1,2,figsize=(3.45,1.9))
Cs=[30,45,60,90,120]
for m in ['b2','full']:
    mu=[sens['C'][(m,C)][0] for C in Cs]; sd=[sens['C'][(m,C)][1] for C in Cs]
    ax[0].errorbar(Cs,mu,yerr=sd,color=COL[m],marker='o',ms=2.5,lw=1,capsize=1.5,label=LAB[m].split(' (')[0])
ax[0].set_xlabel('Capacity (person-weeks/month)'); ax[0].set_ylabel('Avoidable deadline misses'); ax[0].set_title('(a) Capacity',pad=3); ax[0].legend(frameon=False,fontsize=5.2)
Ks=[0.5,1.0,2.0,3.0,4.0]
for m in ['b2','full']:
    mu=[sens['K'][(m,K)][0] for K in Ks]; sd=[sens['K'][(m,K)][1] for K in Ks]
    ax[1].errorbar(Ks,mu,yerr=sd,color=COL[m],marker='o',ms=2.5,lw=1,capsize=1.5)
ax[1].set_xlabel('Wrapper-cost multiplier k'); ax[1].set_title('(b) Gateway/tunnel cost',pad=3)
plt.tight_layout(pad=0.4); plt.savefig(OUT+'fig6.png'); plt.close()
# ---------- Fig 7 CLI ----------
sel=Counter(a['sel'] for a in A0); r=R0['full']
top=sorted(A0,key=lambda a:-a['qes'])[:9]
SH={'Public web/API':'web-api','Internal microservice':'microsvc','Relational DB/store':'database','Mainframe/batch':'mainframe','Message bus':'msg-bus','OT/SCADA':'ot-scada','File transfer/B2B':'sftp-b2b','VPN/remote access':'vpn','PKI/HSM/code signing':'pki-hsm','Legacy thick client':'thick-cli'}
L=[]
L.append('$ python run_on_csv.py --z 12')
L.append('[discover] 400 assets | %d public-key families | %d PKI/HSM foundations'%(len(set(a['alg'] for a in A0)),sum(1 for a in A0 if a['kind']=='found')))
L.append('[score   ] Critical %d | High %d | Moderate %d | Low %d'%(tc['Critical'],tc['High'],tc['Moderate'],tc['Low']))
L.append('[select  ] S1 %d | S2 %d | S3 %d | S4 %d | replace %d'%(sel['S1'],sel['S2'],sel['S3'],sel['S4'],sel['REP']))
L.append('[schedule] plan cost %.0f pw | finish month %s (inf = not reached)'%(r['cost'],r['allmo']))
L.append('')
L.append('ID   TYPE       ALGORITHM    X(y) QES  STRAT DONE(mo)')
L.append('-'*54)
for a in top:
    L.append('%-4d %-10s %-12s %4.1f %5.1f %-5s %4d'%(a['id'],SH[a['type']],a['alg'],a['X'],a['qes'],a['sel'],r['done'].get(a['id'],-1)))
L.append('-'*54)
L.append('[model   ] simulation only; no handshake or rollback tests')
fig=plt.figure(figsize=(3.45,1.95)); fig.patch.set_facecolor('#12161c')
fig.text(0.03,0.97,'\n'.join(L),family='DejaVu Sans Mono',fontsize=4.75,color='#d7e3f0',va='top',linespacing=1.38)
plt.savefig(OUT+'fig7.png',facecolor=fig.get_facecolor()); plt.close()
# ---------- Fig 1 architecture ----------
fig,ax=plt.subplots(figsize=(3.45,4.1)); ax.set_xlim(0,100); ax.set_ylim(0,120); ax.axis('off')
def box(x,y,w,h,txt,fc,fs=6,ec='#333',bold=False,tc='black'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.3,rounding_size=1.5',fc=fc,ec=ec,lw=0.6))
    ax.text(x+w/2,y+h/2,txt,ha='center',va='center',fontsize=fs,weight='bold' if bold else 'normal',color=tc,linespacing=1.15)
def arr(x1,y1,x2,y2,c='#333'):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=6,lw=0.7,color=c))
box(2,104,96,13,'LEGACY ENTERPRISE ESTATE\nWeb/API  |  Databases  |  Mainframe  |  OT/SCADA  |  VPN  |  PKI/HSM  |  Thick clients','#eceff1',5.2,bold=False)
arr(50,104,50,98.5)
box(2,84,96,14,'1  DISCOVERY AND CBOM (planned, not implemented)\nconfig/binary scan  |  certificate and key census  |  passive handshake capture\n\u2192 Cryptographic Bill of Materials','#d6e4f5',6)
arr(50,84,50,78.5)
box(2,64,96,14,'2  QUANTUM EXPOSURE SCORING (QES)\nMosca margin  |  data lifetime  |  exposure  |  algorithm urgency  |  criticality\n\u2192 risk tier per asset','#fbe3d6',6)
arr(50,64,50,58.5)
box(2,34,96,24,'','#e1f2e1',6.2)
ax.text(50,54.5,'3  STRATEGY SELECTOR  (per-asset utility maximisation)',ha='center',va='center',fontsize=6)
for i,(t,c) in enumerate([('S1\nnative\nupgrade','#c0392b'),('S2\nhybrid TLS\ngateway','#2e86ab'),('S3\nPQ tunnel\nencapsulation','#7d5ba6'),('S4\nenvelope\nre-wrap','#3f9c6b')]):
    box(5+i*23.2,36,21,14,t,'white',5.6,ec=c)
arr(50,34,50,28.5)
box(2,14,96,14,'4  DEPENDENCY-AWARE WAVE SCHEDULER\nDAG of PKI/peer dependencies  |  capacity limit  |  value-density ordering\n\u2192 migration waves and plan cost','#f3e5f5',6)
arr(50,14,50,8.5)
box(2,-4,96,12.5,'5  VERIFICATION AND REGISTRY (planned)\ninterop tests  |  rollback tags  |  algorithm registry  |  drift re-scan','#fff3cd',6)
ax.add_patch(FancyArrowPatch((99.5,2),(99.5,91),connectionstyle='arc3,rad=-0.0',arrowstyle='-|>',mutation_scale=6,lw=0.7,color='#888',linestyle='--'))
ax.text(100,45,'feedback',rotation=90,fontsize=5.5,color='#666',va='center',ha='left')
ax.set_ylim(-5,119); ax.set_xlim(0,104)
plt.tight_layout(pad=0.2); plt.savefig(OUT+'fig1.png'); plt.close()
print(json.dumps(summary,indent=0)[:1500])
print('K',sens['K']); print('Z',sens['Z']); print('C',sens['C'])
print(fl); print(hsres,base)
