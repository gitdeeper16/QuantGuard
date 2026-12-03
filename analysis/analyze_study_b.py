import numpy as np, json, math, re
from scipy import stats
rng=np.random.default_rng(20261203)
R={}
G=["X25519","mlkem768","X25519MLKEM768"]
data={}
for g in G:
    arrs=[np.loadtxt(f"tls/res/{g}_r{r}.csv",delimiter=",") for r in (1,2,3)]
    data[g]=arrs
    allv=np.vstack(arrs)
    d={}
    for k,name in enumerate(["client","server","wall"]):
        x=allv[:,k]; d[name]=dict(mean=x.mean(),median=float(np.median(x)),p5=float(np.percentile(x,5)),p95=float(np.percentile(x,95)),p99=float(np.percentile(x,99)),
          rounds=[float(np.median(a[:,k])) for a in arrs])
    tot=allv[:,0]+allv[:,1]; d["total"]=dict(mean=tot.mean(),median=float(np.median(tot)),p5=float(np.percentile(tot,5)),p95=float(np.percentile(tot,95)),p99=float(np.percentile(tot,99)),rounds=[float(np.median(a[:,0]+a[:,1])) for a in arrs])
    d["n"]=len(allv); R[g]=d
def boot_med_diff(a,b,B=4000):
    out=np.empty(B)
    for i in range(B):
        out[i]=np.median(rng.choice(a,len(a)))-np.median(rng.choice(b,len(b)))
    return float(np.median(a)-np.median(b)),float(np.percentile(out,2.5)),float(np.percentile(out,97.5))
cmp={}
for name,idx in [("client",0),("server",1),("total",None)]:
    for g2 in ["mlkem768","X25519MLKEM768"]:
        def col(g):
            A=np.vstack(data[g]); return A[:,0]+A[:,1] if idx is None else A[:,idx]
        a,b=col(g2),col("X25519")
        m,lo,hi=boot_med_diff(a,b)
        u=stats.mannwhitneyu(a,b,alternative="two-sided")
        # common-language effect (prob superiority)
        cl=u.statistic/(len(a)*len(b))
        # per-round diffs
        rd=[float(np.median((x[:,0]+x[:,1]) if idx is None else x[:,idx])-np.median((y[:,0]+y[:,1]) if idx is None else y[:,idx])) for x,y in zip(data[g2],data["X25519"])]
        cmp[f"{g2}_vs_X25519_{name}"]=dict(med_diff=m,lo=lo,hi=hi,p=float(u.pvalue),cles=float(cl),rounds=rd)
R["cmp"]=cmp
# hybrid vs mlkem pure
R["liboqs"]={}
for l in open("tls/res/liboqs_speed.txt"):
    p=l.split(); R["liboqs"][f"{p[0]} {p[1]}"]=dict(iters=int(p[2]),total_s=float(p[3]),us=None)
json.dump(R,open("out/results.json","w"),indent=1)
for g in G:
    print(g,{k:round(R[g][k]['median'],1) for k in ('client','server','wall','total')},"p95 tot",round(R[g]['total']['p95'],1),"rounds tot",[round(x,1) for x in R[g]['total']['rounds']])
for k,v in cmp.items(): print(k,{a:(round(b,3) if isinstance(b,float) else b) for a,b in v.items()})
