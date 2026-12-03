import json, math, numpy as np
R=json.load(open("out/results.json"))
MSS=1448
def segs(b): return max(1,math.ceil(b/MSS))
def rounds_needed(S,icw):
    cw=icw*MSS;tot=0;r=0
    while tot<S: tot+=cw; cw*=2; r+=1
    return r
# measured flights
FL={"X25519":(203,758,80),"mlkem768":(1347,1814,80),"X25519MLKEM768":(1379,1845,80)}
HRR=(1389,99,211,751,74)   # C S C S C  (scenario B)
# ML-DSA accounting
ECDSA_CERT=386; ECDSA_SIG=72; P256PK=65
def cert(pk,sig): return ECDSA_CERT+(pk-P256PK)+(sig-ECDSA_SIG)
auth={}
base=1845
for nm,pk,sig in [("ML-DSA-44",1312,2420),("ML-DSA-65",1952,3309),("ML-DSA-87",2592,4627)]:
    c=cert(pk,sig)
    for n in (1,2):
        S=base-ECDSA_CERT-ECDSA_SIG+n*c+(n-1)*5+sig
        auth[f"{nm}|{n}"]=dict(cert=c,S=S,r10=rounds_needed(S,10),r3=rounds_needed(S,3))
auth["ECDSA|1"]=dict(cert=386,S=1845,r10=rounds_needed(1845,10),r3=rounds_needed(1845,3))
auth["ECDSA|2"]=dict(cert=386,S=1845+386+5,r10=rounds_needed(2236,10),r3=rounds_needed(2236,3))
# latency model
prof={"LAN":(1,1000e6,0.0),"WAN":(50,100e6,0.0),"SAT":(150,20e6,0.01)}
cpu={g:R[g]["total"]["median"]/1000 for g in FL}   # ms
def T(rtt,bw,p,flights,cpu_ms,extra_rtt=0):
    base=2*rtt+extra_rtt*rtt
    ser=sum(flights)*8/bw*1000
    rto=max(200,3*rtt)
    loss=sum((1-(1-p)**segs(f))*rto for f in flights) if p>0 else 0
    return base+cpu_ms+ser+loss
out={}
for pn,(rtt,bw,p) in prof.items():
    o={}
    for g,fl in FL.items(): o[g]=T(rtt,bw,p,fl,cpu[g])
    o["HRR"]=T(rtt,bw,p,HRR,cpu["X25519MLKEM768"]+R["X25519"]["total"]["median"]/1000*0.0,0)+0  # flights already include extra round trip bytes
    o["HRR"]=T(rtt,bw,p,HRR,cpu["X25519MLKEM768"],extra_rtt=1)
    S65=auth["ML-DSA-65|2"]["S"]
    o["HYB_MLDSA65_2"]=T(rtt,bw,p,(1379,S65,80),cpu["X25519MLKEM768"],extra_rtt=auth["ML-DSA-65|2"]["r10"]-1)
    o["HYB_MLDSA65_1"]=T(rtt,bw,p,(1379,auth["ML-DSA-65|1"]["S"],80),cpu["X25519MLKEM768"],extra_rtt=auth["ML-DSA-65|1"]["r10"]-1)
    out[pn]=o
# QKD
def h(x): return 0 if x<=0 or x>=1 else -x*math.log2(x)-(1-x)*math.log2(1-x)
def thr(f):
    lo,hi=0.0,0.5
    for _ in range(80):
        m=(lo+hi)/2
        if 1-(f+1)*h(m)>0: lo=m
        else: hi=m
    return lo
qkd={f:thr(f) for f in (1.0,1.1,1.16,1.2)}
# PLOB
alpha=0.2
plob={L:-math.log2(1-10**(-alpha*L/10)) for L in (10,50,100,200,300,400)}
json.dump(dict(auth=auth,lat=out,qkd=qkd,plob=plob,cpu_ms=cpu),open("out/model.json","w"),indent=1)
print(json.dumps(auth,indent=0)); 
for pn,o in out.items(): print(pn,{k:round(v,2) for k,v in o.items()})
print(qkd); print(plob)
