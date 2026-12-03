import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, json, math
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Circle
NAVY="#1f2a5a";INK="#1a1a2e";GREY="#6b6f86";PAPER="#fbf7ec";CARD="#fffdf7";OCH="#b7791f";TEAL="#2f6f73";RUST="#9c3d2e";PLUM="#6b4a7a"
NT="#e4e7f3";OT="#f6e7c4";TT="#d7e8e6";RT="#efd9d4";GT="#e8e6df"
plt.rcParams.update({"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans","axes.facecolor":CARD,"axes.edgecolor":"#b9b29a","axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,"text.color":INK,"axes.titlesize":9.5,"axes.labelsize":8.5,"xtick.labelsize":8,"ytick.labelsize":8,"legend.fontsize":7.8,"legend.frameon":False})
R=json.load(open("out/results.json"));M=json.load(open("out/model.json"))
def fig(w,h,title=None):
    f=plt.figure(figsize=(w,h),dpi=200);f.patch.set_facecolor(PAPER)
    f.add_artist(Rectangle((0.004,0.004),0.992,0.992,transform=f.transFigure,fc="none",ec="#d8cfb4",lw=1))
    if title: f.text(0.5,0.965,title,ha="center",va="top",fontsize=11,fontweight="bold")
    return f
def canvas(w,h,title):
    f=plt.figure(figsize=(w,h),dpi=200);f.patch.set_facecolor(PAPER);ax=f.add_axes([0,0,1,1]);ax.set_xlim(0,w);ax.set_ylim(0,h);ax.axis("off")
    ax.add_patch(Rectangle((0.06,0.06),w-0.12,h-0.12,fc="none",ec="#d8cfb4",lw=1))
    ax.text(w/2,h-0.34,title,ha="center",va="center",fontsize=11.5,fontweight="bold");return f,ax
def box(ax,x,y,w,h,t="",fc=CARD,ec=NAVY,ls="-",fs=8,fw="normal",tc=INK,lw=1.2):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=0.07",fc=fc,ec=ec,lw=lw,ls=ls))
    if t: ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,fontweight=fw,color=tc,linespacing=1.3)
def arrow(ax,a,b,c=NAVY,ls="-",lw=1.4,ms=12):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=ms,color=c,lw=lw,ls=ls,shrinkA=0,shrinkB=0))
def note(ax,x,y,t,fs=7.5,c=GREY,ha="center",st="normal",fw="normal",va="center"):
    ax.text(x,y,t,ha=ha,va=va,fontsize=fs,color=c,style=st,fontweight=fw,linespacing=1.3)
def save(f,n): f.savefig(f"figs/{n}.png",facecolor=PAPER);plt.close(f)
def clean(ax):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    ax.grid(axis="y",color="#e6dfc9",lw=0.7);ax.set_axisbelow(True)

# ---- F1 LWE geometry
f=fig(7.4,3.7,"Module-LWE: a noisy point near the lattice")
ax=f.add_axes([0.04,0.06,0.5,0.82]);ax.set_aspect("equal");ax.axis("off")
for i in range(-3,5):
    for j in range(-2,5):
        ax.plot(i+0.15*j,j,"o",ms=4.2,color="#8d8fa3",zorder=2)
rng=np.random.default_rng(3)
tp=np.array([2+0.15*2,2.0]);
ax.add_patch(Circle(tp,0.62,fc=OT,ec=OCH,lw=1,ls="--",zorder=1))
pts=tp+rng.normal(0,0.22,(28,2));ax.plot(pts[:,0],pts[:,1],".",ms=5,color=RUST,zorder=3)
ax.plot(*tp,"o",ms=7.5,color=NAVY,zorder=4)
b=tp+np.array([0.34,0.20]);ax.plot(*b,"o",ms=7.5,color=RUST,mec="white",zorder=5)
arrow(ax,(0,0),tp-0.05,c=GREY,lw=1.3);arrow(ax,tp,b-0.03,c=RUST,lw=1.8,ms=11)
ax.text(tp[0]-0.1,tp[1]+0.45,r"$\mathbf{A}\mathbf{s}$ mod $q$",ha="right",fontsize=8,color=NAVY)
ax.text(b[0]+0.15,b[1]-0.1,r"$\mathbf{b}=\mathbf{A}\mathbf{s}+\mathbf{e}$",fontsize=8,color=RUST,fontweight="bold")
ax.text(0.1,-0.45,"0",fontsize=8,color=GREY)
ax.set_xlim(-1.3,5.4);ax.set_ylim(-1.6,4.6)
ax.text(2.0,-1.45,"2-D cartoon of a high-dimensional lattice (not to scale)",ha="center",fontsize=7,color=GREY,style="italic")
ax2=f.add_axes([0.56,0.1,0.42,0.78]);ax2.axis("off");ax2.set_xlim(0,1);ax2.set_ylim(-0.15,1)
box(ax2,0,0.55,1,0.42,"",fc=NT)
ax2.text(0.04,0.9,"ML-KEM-768 parameters (FIPS 203)",fontsize=8.4,fontweight="bold",color=NAVY,va="top")
for i,t in enumerate([r"ring $R_q=\mathbb{Z}_q[X]/(X^{256}+1)$, $q=3329$",r"module rank $k=3$  (secret dimension $256\cdot3=768$)",r"noise $\mathbf{e},\mathbf{s}\sim$ centred binomial, $\eta=2$"]):
    ax2.text(0.04,0.78-i*0.075,t,fontsize=7.8,va="top")
box(ax2,0,-0.12,1,0.6,"",fc=RT,ec=RUST)
ax2.text(0.04,0.43,"Hardness statement",fontsize=8.4,fontweight="bold",color=RUST,va="top")
for i,t in enumerate(["Decision problem: tell $(\\mathbf{A},\\mathbf{b})$ from","$(\\mathbf{A},\\mathbf{u})$ with $\\mathbf{u}$ uniform.","The noise $\\mathbf{e}$ blocks Gaussian elimination;","security is argued from worst-case module-","lattice problems [Langlois–Stehlé] and from","the lack of known quantum speed-ups."]):
    ax2.text(0.04,0.34-i*0.06,t,fontsize=7.4,va="top")
save(f,"f_lwe")

# ---- F2 hybrid flow
f,ax=canvas(7.4,5.3,"Hybrid key exchange inside the TLS 1.3 handshake")
cx,sx=1.6,5.8
for x,t in((cx,"Client"),(sx,"Server")):
    box(ax,x-0.7,4.45,1.4,0.42,t,fc=NT,fw="bold",fs=9);ax.plot([x,x],[4.45,0.75],color="#b9b29a",lw=1.2,ls=(0,(4,3)))
def msg(y,l,r,txt,sub,c):
    arrow(ax,(l,y),(r,y),c=c,lw=1.8);ax.text((l+r)/2,y+0.16,txt,ha="center",fontsize=7.6,fontweight="bold",color=INK)
    ax.text((l+r)/2,y-0.17,sub,ha="center",fontsize=6.8,color=GREY,va="top")
note(ax,cx+0.08,4.12,"KeyGen: (ek, dk) for ML-KEM-768 + X25519 pair",fs=6.8,ha="left")
msg(3.6,cx+0.04,sx-0.04,"ClientHello  [key_share = ek ‖ x25519_pk]","1,184 + 32 = 1,216-byte share · measured flight 1,379 B",NAVY)
note(ax,sx-0.08,3.0,"Encaps(ek) → ct, ss_pq ;  X25519 → ss_dh",fs=6.8,ha="right")
msg(2.45,sx-0.04,cx+0.04,"ServerHello [key_share = ct ‖ x25519_pk] + {EE, Cert, CertVerify, Fin}","1,088 + 32 = 1,120-byte share · measured flight 1,845 B (ECDSA P-256 leaf)",OCH)
note(ax,cx+0.08,1.85,"Decaps(dk, ct) → ss_pq ;  X25519 → ss_dh",fs=6.8,ha="left")
msg(1.35,cx+0.04,sx-0.04,"{Finished}  → application data","measured flight 80 B",NAVY)
box(ax,1.85,0.2,3.9,0.5,"",fc=GT,ec=GREY,ls="--")
ax.text(3.8,0.52,r"shared secret $=\;ss_{pq}\,\Vert\,ss_{dh}$  →  HKDF key schedule",ha="center",fontsize=8,fontweight="bold",color=NAVY)
ax.text(3.8,0.32,"transcript hash covers both shares; both secrets are needed",ha="center",fontsize=6.8,color=GREY)
save(f,"f_flow")

# ---- F3 security logic
f,ax=canvas(7.4,4.2,"Hybrid security: when does the combined key stay secret?")
cells=[(0,0,"classical intact\nPQC intact","SECURE",TT,TEAL),(1,0,"classical broken (CRQC)\nPQC intact","SECURE\nPQC component holds",TT,TEAL),
       (0,1,"classical intact\nPQC broken (cryptanalysis)","SECURE\nclassical component holds",TT,TEAL),(1,1,"classical broken\nPQC broken","INSECURE",RT,RUST)]
ax.text(2.5,3.62,"X25519 component",ha="center",fontsize=8.5,fontweight="bold",color=NAVY)
ax.text(0.2,1.65,"ML-KEM-768\ncomponent",ha="center",fontsize=8.5,fontweight="bold",color=NAVY,rotation=90)
for c,r,t,res,fc,ec in cells:
    x=0.55+c*2.0+ (0 if c==0 else 0.07);y=2.0-r*1.25 if False else (1.98 if r==0 else 0.8)
    box(ax,0.55+c*2.0,1.98-r*1.15,1.92,1.08,"",fc=fc,ec=ec,lw=1.4)
    ax.text(0.55+c*2.0+0.96,1.98-r*1.15+0.8,t,ha="center",va="center",fontsize=7.1,color=INK)
    ax.text(0.55+c*2.0+0.96,1.98-r*1.15+0.3,res,ha="center",va="center",fontsize=7.6,fontweight="bold",color=ec)
ax.text(1.5,3.3,"intact",ha="center",fontsize=7.2,color=GREY);ax.text(3.5,3.3,"broken",ha="center",fontsize=7.2,color=GREY)
box(ax,4.75,0.8,2.45,2.3,"",fc=CARD,ec=GREY)
ax.text(0.3,1.9,"",fontsize=1)
ax.text(5.97,2.95,"Combiner statement",ha="center",fontsize=8.2,fontweight="bold",color=NAVY)
ax.text(5.97,2.45,r"$\mathrm{Adv}_{\mathrm{Hyb}}\;\lesssim\;\min\{\mathrm{Adv}_{pq},\,\mathrm{Adv}_{cl}\}$",ha="center",fontsize=8.6,color=INK)
ax.text(5.97,2.05,r"$\;+\;\mathrm{Adv}_{\mathrm{KDF}}$",ha="center",fontsize=8.6,color=INK)
ax.text(5.97,1.45,"A plain sum of the two advantages\nwould exceed 1 as soon as one\ncomponent fails, so it cannot express\n“secure if at least one holds”.",ha="center",va="center",fontsize=6.9,color=GREY,style="italic")
note(ax,3.7,0.45,"Confidentiality hedge only: authentication (signatures) is a separate question and is not harvestable in the same way.",fs=7.2,c=INK)
save(f,"f_logic")

# ---- F4 sizes
f=fig(7.4,3.5,"Key-share and ciphertext sizes (bytes, log scale)")
ax=f.add_axes([0.08,0.14,0.62,0.72]);clean(ax)
lab=["X25519","ML-KEM-768","X25519MLKEM768"];ek=[32,1184,1216];ct=[32,1088,1120]
x=np.arange(3);b1=ax.bar(x-0.19,ek,0.36,color=NAVY,label="client → server (encapsulation key / share)");b2=ax.bar(x+0.19,ct,0.36,color=OCH,label="server → client (ciphertext / share)")
ax.set_yscale("log");ax.set_ylim(10,6000);ax.set_xticks(x);ax.set_xticklabels(lab)
for b in list(b1)+list(b2): ax.text(b.get_x()+b.get_width()/2,b.get_height()*1.12,f"{int(b.get_height()):,}",ha="center",fontsize=7.4)
ax.set_ylabel("bytes");ax.legend(loc="upper left")
ax=f.add_axes([0.76,0.14,0.21,0.72]);clean(ax)
tot=[64,2272,2336];ax.bar(range(3),tot,color=[GREY,NAVY,PLUM]);ax.set_xticks(range(3));ax.set_xticklabels(["X","ML","Hyb"],fontsize=7.5)
for i,v in enumerate(tot): ax.text(i,v+60,f"{v:,}",ha="center",fontsize=7.2)
ax.set_title("key-exchange total (B)",fontsize=8);ax.set_ylim(0,2800)
save(f,"f_sizes")

# ---- F5 liboqs
def rd(p):
    d={}
    for l in open(p):
        a=l.split();d[(a[0],a[1])]=float(a[3])
    return d
r1=rd("tls/res/liboqs_speed.txt");r2=rd("tls/res/liboqs_speed_run2.txt")
f=fig(7.4,3.4,"ML-KEM primitive cost (liboqs, mean µs per operation)")
ax=f.add_axes([0.08,0.14,0.89,0.72]);clean(ax)
algs=["ML-KEM-512","ML-KEM-768","ML-KEM-1024"];ops=["keygen","encaps","decaps"];cols=[NAVY,OCH,TEAL]
for j,op in enumerate(ops):
    for i,a in enumerate(algs):
        v1,v2=r1[(a,op)],r2[(a,op)];m=(v1+v2)/2;x=i+(j-1)*0.26
        ax.bar(x,m,0.24,color=cols[j],label=op if i==0 else None);ax.plot([x,x],[min(v1,v2),max(v1,v2)],color=INK,lw=1.2);ax.text(x,max(v1,v2)+0.35,f"{m:.1f}",ha="center",fontsize=7)
ax.axhline(30.8,color=RUST,ls="--",lw=1.2);ax.text(2.45,31.6,"X25519 derive ≈ 30.8 µs (OpenSSL speed)",ha="right",fontsize=7.3,color=RUST)
ax.set_xticks(range(3));ax.set_xticklabels(algs);ax.set_ylabel("µs");ax.set_ylim(0,36);ax.legend(ncol=3,loc="upper left")
ax.text(0.99,0.62,"bars: mean of two 3-s runs; whiskers: range of the two runs",transform=ax.transAxes,ha="right",fontsize=6.8,color=GREY)
save(f,"f_kem")

# ---- F6 CPU distribution
G=["X25519","mlkem768","X25519MLKEM768"];NM=["X25519","ML-KEM-768","X25519MLKEM768"];CL=[GREY,NAVY,PLUM]
D={g:np.vstack([np.loadtxt(f"tls/res/{g}_r{r}.csv",delimiter=",") for r in (1,2,3)]) for g in G}
f=fig(7.4,3.6,"Full TLS 1.3 handshake CPU time (30,000 handshakes per group)")
for k,(ttl,fn) in enumerate([("client side",lambda A:A[:,0]),("server side",lambda A:A[:,1]),("client + server",lambda A:A[:,0]+A[:,1])]):
    ax=f.add_axes([0.07+k*0.32,0.14,0.27,0.70]);clean(ax)
    data=[np.clip(fn(D[g]),0,np.percentile(fn(D[g]),99)) for g in G]
    vp=ax.violinplot(data,showextrema=False,widths=0.8)
    for b,c in zip(vp["bodies"],CL): b.set_facecolor(c);b.set_alpha(0.55);b.set_edgecolor(c)
    for i,d in enumerate(data):
        m=np.median(fn(D[G[i]]));ax.plot([i+0.72,i+1.28],[m,m],color=INK,lw=1.6);ax.text(i+1,m*0.0+ax.get_ylim()[0],"",fontsize=1)
        ax.text(i+1.32,m,f"{m:.0f}",fontsize=7.2,va="center")
    ax.set_xticks([1,2,3]);ax.set_xticklabels(["X","ML","Hyb"]);ax.set_title(ttl,fontsize=8.6)
    if k==0: ax.set_ylabel("CPU time per handshake (µs)")
f.text(0.5,0.03,"horizontal bars and numbers: medians (µs); distributions clipped at the 99th percentile; X = X25519, ML = ML-KEM-768, Hyb = X25519MLKEM768",ha="center",fontsize=7,color=GREY)
save(f,"f_cpu")

# ---- F7 wire bytes
f=fig(7.4,3.4,"Measured handshake bytes on the wire, by flight (TLS records)")
ax=f.add_axes([0.2,0.15,0.77,0.68]);clean(ax);ax.grid(axis="y",visible=False);ax.grid(axis="x",color="#e6dfc9",lw=0.7)
rows=[("X25519\n(1 RTT)",[203,758,80],["C","S","C"]),("ML-KEM-768\n(1 RTT)",[1347,1814,80],["C","S","C"]),("X25519MLKEM768\n(1 RTT)",[1379,1845,80],["C","S","C"]),("hybrid offered, server\nX25519-only (HRR)",[1389,99,211,751,74],["C","S","C","S","C"])]
colmap={"C":NAVY,"S":OCH}
for i,(nm,fl,dr) in enumerate(rows[::-1]):
    left=0
    for b,d,k in zip(fl,dr,range(len(fl))):
        ax.barh(i,b,left=left,color=colmap[d],edgecolor=PAPER,height=0.55,alpha=1 if k<3 or True else 1)
        if b>260: ax.text(left+b/2,i,f"{b:,}",ha="center",va="center",fontsize=7,color="white")
        left+=b
    ax.text(left+40,i,f"{left:,} B",va="center",fontsize=7.6,fontweight="bold")
ax.set_yticks(range(4));ax.set_yticklabels([r[0] for r in rows[::-1]],fontsize=7.6);ax.set_xlim(0,3900);ax.set_xlabel("bytes (sum of flights, both directions)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=NAVY,label="client → server"),Patch(color=OCH,label="server → client")],loc="lower right")
save(f,"f_bytes")

# ---- F8 modelled latency
f=fig(7.4,3.7,"Modelled handshake time relative to X25519 (initcwnd = 10)")
ax=f.add_axes([0.08,0.15,0.89,0.68]);clean(ax)
prof=[("LAN  1 ms\n1 Gbps","LAN"),("WAN  50 ms\n100 Mbps","WAN"),("Satellite  150 ms\n20 Mbps, 1% loss","SAT")]
var=[("X25519MLKEM768","hybrid, ECDSA leaf",PLUM),("HRR","hybrid + HRR fallback (+1 RTT)",RUST),("HYB_MLDSA65_1","hybrid, ML-DSA-65, 1-cert chain",TEAL),("HYB_MLDSA65_2","hybrid, ML-DSA-65, 2-cert chain",OCH)]
for j,(k,l,c) in enumerate(var):
    ys=[];
    for pn,key in prof:
        o=M["lat"][key];ys.append((o[k]/o["X25519"]-1)*100)
    xs=np.arange(3)+(j-1.5)*0.2;ax.bar(xs,ys,0.19,color=c,label=l)
    for x,y,(pn,key) in zip(xs,ys,prof): ax.text(x,y+1.2,f"{y:.1f}%",ha="center",fontsize=6.6)
ax.set_xticks(range(3));ax.set_xticklabels([p[0] for p in prof]);ax.set_ylabel("increase vs X25519 baseline (%)");ax.set_ylim(0,78);ax.legend(loc="upper left",fontsize=7.2)
f.text(0.5,0.02,"Analytical model fed with measured CPU time and flight sizes; ML-DSA sizes from FIPS 204. Not a network measurement.",ha="center",fontsize=7,color=GREY)
save(f,"f_lat")

# ---- F9 server flight vs cwnd
A=M["auth"]
f=fig(7.4,3.7,"Server flight size vs. TCP initial window")
ax=f.add_axes([0.1,0.15,0.87,0.68]);clean(ax)
cfg=[("ECDSA|1","ECDSA P-256\n1 cert",GREY),("ML-DSA-44|1","ML-DSA-44\n1 cert",TEAL),("ML-DSA-44|2","ML-DSA-44\n2 certs",TEAL),("ML-DSA-65|1","ML-DSA-65\n1 cert",OCH),("ML-DSA-65|2","ML-DSA-65\n2 certs",OCH),("ML-DSA-87|2","ML-DSA-87\n2 certs",RUST)]
for i,(k,l,c) in enumerate(cfg):
    S=A[k]["S"]/1000;ax.bar(i,S,0.6,color=c);ax.text(i,S+0.4,f"{S:.1f} kB",ha="center",fontsize=7.4)
ax.axhline(14.48,color=NAVY,ls="--",lw=1.3);ax.text(5.45,14.9,"initcwnd 10 → 14.5 kB",ha="right",fontsize=7.4,color=NAVY)
ax.axhline(4.344,color=PLUM,ls=":",lw=1.5);ax.text(-0.45,4.75,"initcwnd 3 → 4.3 kB",ha="left",fontsize=7.4,color=PLUM)
ax.axhspan(8,12,color="#e8dcc0",alpha=0.55,zorder=0);ax.text(-0.45,11.5,"range stated in the\nsupplied draft (8–12 kB)",fontsize=6.8,color=GREY,va="top")
ax.set_xticks(range(len(cfg)));ax.set_xticklabels([c[1] for c in cfg],fontsize=7.4);ax.set_ylabel("server first flight (kB)");ax.set_ylim(0,23)
f.text(0.5,0.02,"X25519MLKEM768 key share. ECDSA bar measured; ML-DSA bars computed from FIPS 204 sizes plus the measured framing.",ha="center",fontsize=7,color=GREY)
save(f,"f_cwnd")

# ---- F10 negotiation
f,ax=canvas(7.4,4.6,"Negotiation outcomes, same binary (configuration string only)")
panels=[("A  both sides hybrid",[("C","ClientHello  1,379"),("S","ServerHello…Fin  1,845"),("C","Finished  80")],TEAL,"1 RTT · hybrid"),
        ("B  client hybrid + X25519,\nserver X25519-only",[("C","ClientHello  1,389"),("S","HelloRetryRequest  99"),("C","ClientHello₂  211"),("S","ServerHello…Fin  751"),("C","Finished  74")],RUST,"2 RTT · X25519 · +1 RTT"),
        ("C  client prefers X25519,\nserver prefers hybrid",[("C","ClientHello  205"),("S","ServerHello…Fin  768"),("C","Finished  80")],OCH,"1 RTT · X25519 (no upgrade)"),
        ("D  client offers hybrid only,\nserver X25519-only",[("C","ClientHello (hybrid share only)"),("S","fatal alert: no suitable key share")],GREY,"handshake fails (fail-closed)")]
for k,(ttl,steps,c,res) in enumerate(panels):
    x0=0.35+k*1.78;ax.text(x0+0.82,4.0,ttl,ha="center",va="center",fontsize=7.3,fontweight="bold",color=INK)
    ax.plot([x0+0.12,x0+0.12],[0.95,3.55],color="#b9b29a",lw=1,ls=(0,(4,3)));ax.plot([x0+1.52,x0+1.52],[0.95,3.55],color="#b9b29a",lw=1,ls=(0,(4,3)))
    ax.text(x0+0.12,3.7,"C",ha="center",fontsize=7.5,fontweight="bold");ax.text(x0+1.52,3.7,"S",ha="center",fontsize=7.5,fontweight="bold")
    y=3.3
    for d,t in steps:
        a,b=(x0+0.14,x0+1.5) if d=="C" else (x0+1.5,x0+0.14)
        arrow(ax,(a,y),(b,y),c=c if t.startswith(("Hello","Server","Client")) or True else NAVY,lw=1.3,ms=9);ax.text(x0+0.82,y+0.12,t,ha="center",fontsize=5.6);y-=0.52
    note(ax,x0+0.82,0.62,res,fs=7.3,c=c,fw="bold")
note(ax,3.7,0.22,"Bytes are TLS record bytes for each flight, taken from the first handshake of each 3,000-handshake run. HRR = HelloRetryRequest.",fs=7)
save(f,"f_neg")

# ---- F11 Mosca
f=fig(7.4,3.5,"Mosca margin  X + Y − Z  (years); positive = exposed to harvest-now-decrypt-later")
cls=[("1","session tokens",0.2,2),("2","public web traffic",2,3.5),("3","corporate IP",12,4),("4","health records",30,5),("5","archived state data",50,8)]
cmap=matplotlib.colors.LinearSegmentedColormap.from_list("m",["#d7e8e6","#fbf7ec","#efd9d4","#9c3d2e"])
Xg,Yg=np.meshgrid(np.linspace(0,15,200),np.linspace(0,56,200))
for k,Z in enumerate((10,15,20)):
    ax=f.add_axes([0.07+k*0.32,0.17,0.26,0.66]);Mg=Xg*0+Yg+Xg-Z
    cs=ax.contourf(Xg,Yg,Mg,levels=np.linspace(-20,50,15),cmap=cmap,vmin=-20,vmax=50)
    ax.set_ylim(0,56)
    ax.contour(Xg,Yg,Mg,levels=[0],colors=[INK],linewidths=1.6)
    for n,_,X,Y in cls: ax.plot(Y,X,"o",ms=9,color="white",mec=NAVY,mew=1);ax.text(Y,X,n,ha="center",va="center",fontsize=6.6,color=NAVY,fontweight="bold")
    ax.set_title(f"Z = {Z} years",fontsize=8.6);ax.set_xlabel("Y  migration time (years)")
    if k==0: ax.set_ylabel("X  confidentiality lifetime (years)")
    ax.text(14.6,1.2,"X + Y = Z",ha="right",fontsize=6.6,color=INK)
f.text(0.5,0.03,"Illustrative: Z is a scenario parameter, not a forecast. Numbered points are the synthetic data classes of Table 11.",ha="center",fontsize=7,color=GREY)
save(f,"f_mosca")

# ---- F12 agility architecture
f,ax=canvas(7.4,5.6,"Crypto-agile layering and the change points it isolates")
L=[(4.15,"Applications","web services · VPN clients · embedded firmware",NT,NAVY),(3.2,"Transport & protocol interfaces","TLS 1.3 · IPsec/IKEv2 · SSH · QUIC",OT,OCH),(1.55,"Crypto-agility layer","",TT,TEAL),(0.45,"Cryptographic providers","OpenSSL providers · PKCS#11 / HSM · liboqs",NT,NAVY)]
hts={4.15:0.7,3.2:0.7,1.55:1.35,0.45:0.8}
for y,t,s,fc,ec in L:
    box(ax,0.35,y,5.3,hts[y],"",fc=fc,ec=ec);ax.text(0.5,y+hts[y]-0.17,t,fontsize=8.6,fontweight="bold",va="center",color=ec)
    if s: ax.text(0.5,y+0.2,s,fontsize=7.4,va="center",color=INK)
for x,t in ((0.5,"Policy and negotiation\nengine"),(2.15,"Provider abstraction\ninterface"),(3.8,"Telemetry and\nCBOM inventory")):
    box(ax,x,1.65,1.55,0.78,t,fc=CARD,ec=TEAL,fs=7.4)
for y0,y1 in ((4.15,3.9),(3.2,2.9),(1.55,1.25)): arrow(ax,(3.0,y0),(3.0,y1),c=GREY,lw=1.3,ms=10)
box(ax,5.95,0.45,1.15,4.4,"",fc="#f3efe2",ec=RUST,ls="--")
ax.text(6.52,4.6,"Observed",ha="center",fontsize=8,fontweight="bold",color=RUST)
for i,t in enumerate(["Study C:\nkey-exchange\ngroup changed by\none config\nstring; no\nrebuild.","Not shown:\ncertificate\nsignature\nalgorithms\n(need TLS\nsigalg support\nin the stack)."]):
    ax.text(6.52,3.75-i*1.7,t,ha="center",va="center",fontsize=6.6,color=INK)
save(f,"f_agile")

# ---- F13 roadmap
f=fig(7.4,3.6,"Four-phase migration roadmap (months from programme start)")
ax=f.add_axes([0.32,0.2,0.65,0.62]);clean(ax);ax.grid(axis="y",visible=False);ax.grid(axis="x",color="#e6dfc9")
ph=[("1  Discovery and CBOM",0,6,NAVY),("2  Hybrid key exchange at the edge",6,18,PLUM),("3  PKI and signature upgrade",18,30,OCH),("4  Retire classical fallbacks",30,48,GREY)]
for i,(n,a,b,c) in enumerate(ph[::-1]):
    ax.barh(i,b-a,left=a,color=c,height=0.55);ax.text((a+b)/2,i,f"M{a}–M{b}" if n[0]!="4" else f"from M{a} (open-ended)",ha="center",va="center",color="white",fontsize=7.4,fontweight="bold")
ax.set_yticks(range(4));ax.set_yticklabels([p[0] for p in ph[::-1]],fontsize=7.8);ax.set_xlim(0,48);ax.set_xlabel("months")
ax.annotate("HNDL exposure closed for\nTLS/VPN key exchange",xy=(18,2),xytext=(21,3.25),fontsize=7,color=PLUM,arrowprops=dict(arrowstyle="-",color=PLUM,lw=0.8))
f.text(0.5,0.035,"Calendar anchors are programme-specific. NIST IR 8547 (final, Oct 2026):\nquantum-vulnerable key establishment deprecated after 2030, disallowed after 2035.",ha="center",fontsize=6.9,color=GREY)
save(f,"f_road")

# ---- F14 QKD
def h2(x): x=np.clip(x,1e-12,1-1e-12);return -x*np.log2(x)-(1-x)*np.log2(1-x)
f=fig(7.4,3.4,"QKD secret-key fraction and the loss-limited ceiling")
ax=f.add_axes([0.08,0.17,0.40,0.66]);clean(ax);e=np.linspace(0,0.13,400)
for fv,c in ((1.0,NAVY),(1.1,OCH),(1.2,RUST)):
    r=np.clip(1-fv*h2(e)-h2(e),0,None);ax.plot(e*100,r,color=c,lw=1.8,label=f"f = {fv:.1f}  (threshold {M['qkd'][str(fv)]*100:.1f}%)");t=M["qkd"][str(fv)] if str(fv) in M["qkd"] else None
    if t: ax.plot(t*100,0,"o",color=c,ms=5)
ax.set_xlabel("QBER  e (%)  [phase error = bit error]");ax.set_ylabel(r"$r=1-f\,h(e)-h(e)$");ax.set_ylim(0,1.02);ax.legend(loc="upper right")
ax=f.add_axes([0.58,0.17,0.39,0.66]);clean(ax);L=np.linspace(20,400,300);eta=10**(-0.2*L/10);ax.semilogy(L,-np.log2(1-eta),color=TEAL,lw=1.8)
ax.set_xlabel("fibre length L (km), 0.2 dB/km");ax.set_ylabel("bits per channel use  (PLOB bound)");ax.set_ylim(1e-9,2)
ax.text(0.97,0.9,r"$-\log_2(1-\eta)$",transform=ax.transAxes,ha="right",fontsize=8.5)
save(f,"f_qkd")

# ---- F15 capacity
J=R
dsrv=J["cmp"]["X25519MLKEM768_vs_X25519_server"]["med_diff"];dcli=J["cmp"]["X25519MLKEM768_vs_X25519_client"]["med_diff"]
rate=np.logspace(3,5,50)
f=fig(7.4,3.4,"Capacity planning: marginal cost of hybrid key exchange")
ax=f.add_axes([0.08,0.17,0.40,0.66]);clean(ax)
ax.loglog(rate,rate*dsrv/1e6,color=PLUM,lw=1.9,label=f"server CPU (+{dsrv:.0f} µs / handshake)");ax.loglog(rate,rate*dcli/1e6,color=NAVY,lw=1.9,ls="--",label=f"client CPU (+{dcli:.0f} µs)")
ax.set_xlabel("new TLS connections per second");ax.set_ylabel("extra CPU cores");ax.legend(loc="upper left")
ax=f.add_axes([0.58,0.17,0.39,0.66]);clean(ax)
ax.loglog(rate,rate*1087*8/1e6,color=OCH,lw=1.9,label="egress  (+1,087 B)");ax.loglog(rate,rate*1176*8/1e6,color=TEAL,lw=1.9,ls="--",label="ingress  (+1,176 B)")
ax.set_xlabel("new TLS connections per second");ax.set_ylabel("extra bandwidth (Mbit/s)");ax.legend(loc="upper left")
save(f,"f_cap")
print("ok")
