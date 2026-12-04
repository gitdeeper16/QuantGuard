import json, re
exec(open("figs_qg.py").read().split("# ---- F1 LWE geometry")[0])
P=json.load(open("out/p2.json"))
def tag(f,t,x=0.5,y=0.012,c=GREY): f.text(x,y,t,ha="center",va="bottom",fontsize=7,color=c,style="italic")
# ---------- G1 QUIC wire / budget
f=fig(7.4,3.9,"QUIC packetisation and the server byte budget  [A]")
ax=f.add_axes([0.06,0.14,0.30,0.70]);ax.axis("off");ax.set_xlim(0,1);ax.set_ylim(0,1)
note(ax,0.5,0.97,"Client first flight (RFC 9000, Sec. 8.1)",fs=8,c=INK,fw="bold")
for i,(nm,n) in enumerate((("X25519 only (198 B ClientHello)",1),("X25519MLKEM768 (1,374 B ClientHello)",2))):
    y=0.62-i*0.42;note(ax,0.0,y+0.28,nm,fs=7.4,c=INK,ha="left")
    for k in range(n):
        box(ax,0.02+k*0.48,y,0.44,0.2,"1,200 B\nInitial",fc=NT if k==0 else OT,fs=7.4)
    note(ax,0.02,y-0.07,"server budget = 3 × %s = %s B"%(format(1200*n,","),format(3600*n,",")),fs=7.2,c=RUST,ha="left",fw="bold")
rows=P["quic_rounds"];lab=[r["cfg"].replace("|1"," · 1 cert").replace("|2"," · 2 certs").replace("ECDSA","ECDSA-P256") for r in rows]
ax2=f.add_axes([0.52,0.14,0.45,0.70]);y=np.arange(len(rows))[::-1]
cols=[TEAL if r["S_quic"]<=7200 else (OCH if r["S_quic"]<=12000 else RUST) for r in rows]
ax2.barh(y,[r["S_quic"]/1000 for r in rows],color=cols,height=0.62)
for yy,r in zip(y,rows): ax2.text(r["S_quic"]/1000+0.3,yy,"%.1f kB"%(r["S_quic"]/1000),va="center",fontsize=7)
for xv,l,c,ha in ((7.2,"7.2 kB budget",NAVY,"right"),(12.0,"12.0 kB cwnd",GREY,"left")):
    ax2.axvline(xv,color=c,ls="--",lw=1);ax2.text(xv+(0.2 if ha=="left" else -0.2),len(rows)-0.35,l,fontsize=6.6,color=c,va="bottom",ha=ha)
ax2.set_yticks(y);ax2.set_yticklabels(lab,fontsize=7.2);ax2.set_xlim(0,27);ax2.set_ylim(-0.6,len(rows)+0.9);ax2.set_xlabel("server handshake flight in QUIC (kB)");clean(ax2);ax2.grid(axis="y",visible=False);ax2.grid(axis="x",color="#e6dfc9",lw=0.7)
tag(f,"Model: Initial header 28 B + 16 B tag + 4 B CRYPTO header; flight sizes from the Part I model; QUIC framing replaces TLS record framing.")
save(f,"g_quic")
# ---------- G2 TTFB
f=fig(7.4,3.6,"Time to first response byte by transport and resumption  [A, I]")
modes=[("tcp_full","TCP + TLS, full",NAVY),("quic_full","QUIC, full",TEAL),("tcp_0rtt","TCP + TLS, 0-RTT",OCH),("quic_0rtt","QUIC, 0-RTT",RUST)]
for pi,(cfg,ttl) in enumerate((("ECDSA|1","Hybrid KEM, ECDSA chain"),("ML-DSA-65|2","Hybrid KEM, 2-cert ML-DSA-65 chain"))):
    ax=f.add_axes([0.075+pi*0.5,0.27,0.41,0.55]);paths=list(P["ttfb"]);x=np.arange(len(paths))
    for k,(m,l,c) in enumerate(modes):
        v=[P["ttfb"][p][cfg][m] for p in paths];ax.bar(x+(k-1.5)*0.2,v,0.19,color=c,label=l if pi==0 else None)
    ax.set_xticks(x);ax.set_xticklabels([p.replace(" (illustrative)","\n(illus.)").replace("Terrestrial WAN","Terr.\nWAN") for p in paths],fontsize=7);ax.set_yscale("log");ax.set_ylim(30,4000)
    ax.set_title(ttl,fontsize=8.2);ax.set_ylabel("TTFB (ms), log" if pi==0 else "");clean(ax)
f.legend(loc="lower center",ncol=4,fontsize=7.2,bbox_to_anchor=(0.5,0.06))
tag(f,"RTT: 50 / 40 / 150 / 600 ms assumed [I]; extra rounds from the packetisation model [A]; CPU and loss omitted (CPU below 1 ms, Study E).")
save(f,"g_ttfb")
# ---------- G3 resumption measured
E=P["E"];f=fig(7.4,3.7,"Resumption and 0-RTT: measured CPU and bytes  [M]")
ax=f.add_axes([0.07,0.17,0.43,0.66]);x=np.arange(3);mm=("full","resume","zrtt");nm=("Full","Resumed\n(psk_dhe_ke)","0-RTT\n(early data)")
for k,(g,c) in enumerate((("X25519",NAVY),("X25519MLKEM768",OCH))):
    cl=[np.mean(E[g][m]["cli"]) for m in mm];sv=[np.mean(E[g][m]["srv"]) for m in mm]
    ax.bar(x+(k-0.5)*0.36,cl,0.34,color=c,alpha=0.55);ax.bar(x+(k-0.5)*0.36,sv,0.34,bottom=cl,color=c,label=g)
    for xi,(a,b) in enumerate(zip(cl,sv)): ax.text(xi+(k-0.5)*0.36,a+b+10,"%d"%(a+b),ha="center",fontsize=6.8)
ax.set_xticks(x);ax.set_xticklabels(nm,fontsize=7.4);ax.set_ylabel("CPU per handshake (µs)");ax.set_ylim(0,1050);clean(ax);ax.legend(loc="upper right",fontsize=7)
ax.text(0.02,0.94,"lower segment: client,\nupper: server",transform=ax.transAxes,fontsize=6.6,color=GREY,va="top")
ax=f.add_axes([0.58,0.17,0.40,0.66]);B=P["E_bytes"]
for k,(g,c) in enumerate((("X25519",NAVY),("X25519MLKEM768",OCH))):
    a=[B[g][m][0] for m in mm];b=[B[g][m][1] for m in mm]
    ax.bar(x+(k-0.5)*0.36,a,0.34,color=c,alpha=0.55);ax.bar(x+(k-0.5)*0.36,b,0.34,bottom=a,color=c)
    for xi,(p,q) in enumerate(zip(a,b)): ax.text(xi+(k-0.5)*0.36,p+q+40,format(p+q,","),ha="center",fontsize=6.8)
ax.set_xticks(x);ax.set_xticklabels(nm,fontsize=7.4);ax.set_ylabel("bytes on the wire (TLS records)");ax.set_ylim(0,3900);clean(ax)
tag(f,"3 runs × 3,000 handshakes per group and mode; bars show the mean of the three run medians. Full handshake includes one NewSessionTicket.")
save(f,"g_resume")
# ---------- G4 replay schematic
f,ax=canvas(7.4,3.9,"0-RTT replay: what the harness did and what it observed  [M]")
box(ax,0.35,2.55,1.5,0.7,"Client\n(valid ticket)",fc=NT,fs=8);box(ax,3.4,2.55,1.5,0.7,"Server\nconnection 1",fc=NT,fs=8);box(ax,5.5,2.55,1.5,0.7,"Server\nconnection 2…11",fc=RT,ec=RUST,fs=8)
arrow(ax,(1.85,2.9),(3.4,2.9));note(ax,2.62,3.14,"ClientHello + early data\n(1,553 B, hybrid)",fs=6.8,c=INK)
box(ax,1.7,1.7,2.2,0.5,"Attacker records the flight",fc=OT,ec=OCH,fs=7.6);arrow(ax,(2.4,2.55),(2.4,2.2),c=OCH,ls="--")
arrow(ax,(3.9,1.95),(6.25,2.55),c=RUST);note(ax,5.45,2.05,"byte-identical replay",fs=6.8,c=RUST)
for i,(l,v,c) in enumerate((("stateless tickets, anti-replay ON (default)","0 / 10 accepted",TEAL),("stateful tickets (server cache), anti-replay ON","0 / 10 accepted",TEAL),("stateless tickets, SSL_OP_NO_ANTI_REPLAY","10 / 10 accepted",RUST))):
    box(ax,0.5,1.0-i*0.38+0.0,4.4,0.31,l,fc=CARD,ec=GREY,fs=7.2,tc=INK);box(ax,4.95,1.0-i*0.38,1.9,0.31,v,fc=GT if c==TEAL else RT,ec=c,fs=7.6,fw="bold",tc=c)
note(ax,3.7,0.1,"Same result for X25519 and X25519MLKEM768. OpenSSL 3.0.13 anti-replay state is per process; a multi-server fleet is not covered.",fs=6.6,c=GREY)
save(f,"g_replay")
# ---------- G5 constrained matrix
f,ax=canvas(7.4,5.4,"Feasibility of a full hybrid handshake on constrained links  [A; inputs C]")
cols=["Technology","Link limits used","Hybrid ClientHello\n+ ECDSA chain","PQ certificate\nchain (15.7 kB)","Resumed\n(psk_dhe_ke)","Verdict"]
cx=[0.2,1.35,2.95,4.15,5.3,6.35];wd=[1.1,1.55,1.15,1.1,1.0,0.95]
rows=[("Cortex-M4 / ESP32\n(over Wi-Fi/BLE/serial)","RAM, CPU (not link)","fits if buffers\n≥ 4 kB; CPU TBD","needs record-size\nlimit; RAM-bound","same CPU as full\nKEM; RAM small","conditional"),
("LoRaWAN EU868","51–222 B payload;\n1% duty cycle","7–29 uplinks;\n4–134 min","infeasible","8–31 uplinks;\nminutes–hours","infeasible"),
("NB-IoT (Rel-13)","TBS 125 B up,\n85 B down","12 up / 22 down\nblocks","185 down blocks","13 up / 17 down\nblocks","conditional"),
("LTE-M (Cat-M1)","~1 Mbit/s peak;\nRTT-bound","fits","fits; +1 RTT","fits","feasible"),
("Satellite GEO/MEO/LEO","RTT 0.5 s/108/7 ms\n(lower bounds)","RTT-bound","+1 RTT (QUIC: 3 RTT\nat GEO = 1.8 s)","saves 1–2 RTT","feasible, RTT-bound")]
for c0,w,h in zip(cx,wd,cols): box(ax,c0,4.4,w-0.04,0.5,h,fc=NAVY,ec=NAVY,fs=7,fw="bold",tc="white")
vc={"conditional":OT,"infeasible":RT,"feasible":TT,"feasible, RTT-bound":TT}
for i,r in enumerate(rows):
    y=3.62-i*0.72
    for j,(c0,w,t) in enumerate(zip(cx,wd,r)):
        fc=CARD
        if j==5: fc=vc[t]
        elif j in (2,3,4):
            fc={"infeasible":RT}.get(t,CARD)
        box(ax,c0,y,w-0.04,0.64,t,fc=fc,ec="#b9b29a",fs=6.4,lw=0.8)
note(ax,3.7,0.3,"Sources: LoRaWAN payloads (TTN EU868 table, C); NB-IoT block sizes (Wang et al., C); airtime by the Semtech formula (A).\n'Infeasible' means hours of airtime under duty-cycle limits, not a protocol error.",fs=6.6)
save(f,"g_constr")
# ---------- G6 capacity
f=fig(7.4,3.3,"Server CPU needed at 100,000 handshakes per second  [M → A]")
ax=f.add_axes([0.09,0.2,0.55,0.62]);C=P["cap"];x=np.arange(3);nm=("Full","Resumed","0-RTT")
for k,(g,c) in enumerate((("X25519",NAVY),("X25519MLKEM768",OCH))):
    v=[np.mean(C[f"{g}|{m}"]["cores"]) for m in mm];ax.bar(x+(k-0.5)*0.36,v,0.34,color=c,label=g)
    for xi,t in enumerate(v): ax.text(xi+(k-0.5)*0.36,t+0.5,"%.1f"%t,ha="center",fontsize=7)
ax.set_xticks(x);ax.set_xticklabels(nm);ax.set_ylabel("core-equivalents (server side)");ax.set_ylim(0,44);clean(ax);ax.legend(loc="upper left",fontsize=7.2)
ax=f.add_axes([0.73,0.2,0.24,0.62]);B=P["bw"];labs=["X25519\nfull","Hybrid\nfull","Hybrid\n0-RTT"];vals=[B["X25519|full"]["gbps"],B["X25519MLKEM768|full"]["gbps"],B["X25519MLKEM768|zrtt"]["gbps"]]
ax.bar(range(3),vals,color=[NAVY,OCH,RUST],width=0.6)
for i,v in enumerate(vals): ax.text(i,v+0.05,"%.1f"%v,ha="center",fontsize=7)
ax.set_xticks(range(3));ax.set_xticklabels(labs,fontsize=6.8);ax.set_ylabel("Gbit/s of handshake traffic");ax.set_ylim(0,3.3);clean(ax)
tag(f,"Cores = rate × median server CPU of Study E (ECDSA test certificate, in-memory, no I/O or kernel cost). Bytes: both directions, no IP/TCP headers.")
save(f,"g_cap")
# ---------- G7 side channels
f,ax=canvas(7.4,4.8,"Side-channel axes versus deployment environment  [C, I]")
axes=["Timing","Power / EM","Fault injection","Cache / µ-arch"];envs=["Cloud server\n(remote adversary)","Shared host\n(co-tenant)","Edge / gateway\n(physical access\nunlikely)","IoT MCU\n(physical access)"]
L=[[2,3,1,3],[1,2,1,3],[1,1,3,1],[2,1,1,1]] # placeholder, redefined below
rate={ (0,0):(2,"remote timing\nconst-time code"),(0,1):(1,"limited"),(0,2):(1,"limited"),(0,3):(1,"limited"),
       (1,0):(3,"cache probes\nconst-time, no secret-\ndependent tables"),(1,1):(1,"n/a"),(1,2):(1,"n/a"),(1,3):(1,"n/a")}
risk={"Timing":[3,3,2,2],"Power / EM":[1,1,2,3],"Fault injection":[1,1,2,3],"Cache / µ-arch":[2,3,2,1]}
mit={"Timing":"constant-time\nFO decaps; X25519\nMontgomery ladder","Power / EM":"masking (first order\n≈ 3.5× cycles [C])","Fault injection":"double-check /\nre-encryption\n+ redundancy","Cache / µ-arch":"no secret-indexed\nloads; core pinning"}
shade={1:TT,2:OT,3:RT};lab={1:"lower",2:"medium",3:"higher"}
x0=1.3;cw=1.2
for j,e in enumerate(envs): box(ax,x0+j*cw,3.35,cw-0.06,0.62,e,fc=NAVY,ec=NAVY,fs=6.5,fw="bold",tc="white")
box(ax,x0+4*cw,3.35,1.1,0.62,"Primary\nmitigation",fc=NAVY,ec=NAVY,fs=6.8,fw="bold",tc="white")
for i,a in enumerate(axes):
    y=2.57-i*0.78;box(ax,0.15,y,1.12,0.7,a,fc=NT,fs=7.4,fw="bold")
    for j in range(4): box(ax,x0+j*cw,y,cw-0.06,0.7,lab[risk[a][j]],fc=shade[risk[a][j]],ec="#b9b29a",fs=7.2,lw=0.8)
    box(ax,x0+4*cw,y,1.1,0.7,mit[a],fc=CARD,ec="#b9b29a",fs=5.6,lw=0.8)
note(ax,3.7,0.08,"Relative exposure is an illustrative judgement [I] built on the literature [C]; it is not a measured risk score.",fs=6.8)
save(f,"g_side")
# ---------- G8 timing test
f=fig(7.4,3.0,"Decapsulation timing test (dudect-style)  [M]")
ax=f.add_axes([0.08,0.2,0.88,0.62]);import re as _re
rs=[open(f"tls/res2/J_dudect_run{i}.txt").read().splitlines() for i in (1,2)]
lbl=["fixed vs fresh-valid ct","fixed vs random-invalid ct"];xs=[];vals=[];cols=[];names=[]
for e in (0,1):
    for ri in (0,1):
        t=[float(v) for v in _re.findall(r"t\((?:uncropped|crop<=p\d+)\)=(-?[\d.]+)",rs[ri][e])]
        for k,v in enumerate(t): xs.append(e*12+ri*5.5+k*0.9);vals.append(v);cols.append(NAVY if ri==0 else OCH)
ax.bar(xs,vals,0.8,color=cols);ax.axhline(4.5,color=RUST,ls="--",lw=1);ax.axhline(-4.5,color=RUST,ls="--",lw=1);ax.text(23.3,4.9,"|t| = 4.5",color=RUST,fontsize=7,ha="right")
ax.set_ylim(-14,9);ax.set_xticks([2.1,14.1]);ax.set_xticklabels(lbl,fontsize=7.6);ax.set_ylabel("Welch t");clean(ax)
ax.text(0.12,0.04,"run 1 (navy) | run 2 (ochre); five bars each: uncropped, ≤p50, ≤p75, ≤p90, ≤p99",transform=ax.transAxes,fontsize=6.8,color=GREY)
tag(f,"ML-KEM-768 decapsulation (liboqs, x86-64), 200,000 measurements per experiment; positive control (leaky compare): |t| > 10,000 after cropping.")
save(f,"g_timing")
print("ok")
