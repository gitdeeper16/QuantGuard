from p2_base import *
from p2_c1 import D, E, mean, f0, comma
import re

def sidechan():
    H1("8. Side Channels: Four Axes and Their Mitigations")
    P("Post-quantum key exchange moves secret-dependent computation into new code (polynomial arithmetic, sampling, the re-encryption check of the Fujisaki–Okamoto transform). The four classic axes apply; what changes is which one dominates in a given deployment.")
    H2("8.1 Axes, evidence and mitigations")
    TBL("sc", "Side-channel axes for the hybrid key exchange. Evidence and mitigation cost are cited or derived; the exposure ranking by environment is in {F:side}. [C]", ["Axis", "What leaks", "Evidence [C]", "Mitigation matched to the threat"], [
        ["Timing", "Secret-dependent branches, divisions or memory timing in decapsulation, sampling or the X25519 ladder", "KyberSlash: secret-dependent division timing in widely used Kyber code [[kyberslash]]; constant-time testing as a method [[dudect]]", "Constant-time code with no secret-dependent branch, index or division; X25519 as a fixed-schedule Montgomery ladder [[curve25519]]; implicit-rejection selection without a branch; test with a leakage detector"],
        ["Power / EM", "Instantaneous power during polynomial arithmetic and message decoding", "Single-trace attack on masked Ring-LWE encryption [[primas]]; masking of Kyber to higher order [[bos21]]", "Masking (first order or higher) of decapsulation; the Montgomery ladder gives a regular schedule against simple power analysis, but it is not masking and does not stop differential attacks on its own"],
        ["Fault injection", "Faulted intermediate values reveal key bits through the decapsulation result", "Fault attacks on CCA-secure lattice KEMs [[pessl]]", "Double-check: compute critical steps twice and compare, verify the re-encryption, redundant flags with a fail-closed abort; hardware glitch detectors on devices with physical access"],
        ["Cache / µ-architecture", "Secret-indexed table lookups and shared-cache timing", "Class of attacks on co-tenant hosts; no ML-KEM-specific result was re-read here", "No secret-indexed loads; twiddle-factor tables are indexed by public loop counters; pin or partition cores on shared hosts; check compiled output, not only source"]], [0.12, 0.24, 0.26, 0.38])
    P("A point specific to the hybrid design <b>[A]</b>. The combiner bound of Part I is cryptographic: the session key stays secret if either component secret stays secret. The same structure helps against implementation attacks, because an adversary who recovers only the ML-KEM or only the X25519 secret from a leak learns one of two inputs to the key schedule. It does not help if the same channel leaks both, which is the usual case for a power or fault attacker with physical access, so the hybrid design is not a substitute for protected implementations.")
    FIG("side", "g_side", "Illustrative relative exposure of each axis in four deployment environments, and the primary mitigation. The ranking is a judgement [I] built on the cited work [C], not a measurement.")
    H2("8.2 Study J: a dudect-style timing test of ML-KEM-768 decapsulation [M]")
    P("Method. The test follows the fixed-versus-random design of dudect [[dudect]]: measurements of two input classes are interleaved in random order, timed with the time-stamp counter, and compared with Welch's t-test, uncropped and cropped at the 50th, 75th, 90th and 99th percentile; |t| > 4.5 is treated as evidence of a difference. Experiment 0 compares a fixed valid ciphertext with fresh valid ciphertexts; experiment 1 compares it with random (invalid) ciphertexts, which exercise the implicit-rejection path; experiment 2 is a positive control, an early-exit comparison, to show that the test can detect a leak. 200,000 measurements per experiment, two runs, pinned to one core, liboqs 0.18.0-dev ML-KEM-768 (the Part I build, x86-64 without AVX2).")
    TBL("J", "Welch t statistics of the dudect-style test, run 1 / run 2. Threshold |t| = 4.5. [M]", ["Experiment", "Uncropped", "Cropped ≤ p50", "≤ p75", "≤ p90", "≤ p99"], [
        ["0: fixed vs fresh valid ciphertext", "0.52 / −0.06", "1.13 / 2.33", "−1.16 / −2.93", "−0.37 / −0.96", "0.19 / −2.05"],
        ["1: fixed vs random invalid ciphertext", "2.09 / −0.72", "<b>−10.45 / −4.69</b>", "1.98 / 3.04", "−0.84 / 0.33", "0.44 / 0.11"],
        ["2: positive control (early-exit compare)", "179.9 / 169.6", "undefined (zero variance)", "70,367 / 17,553", "70,367 / 23,617", "24,034 / 18,995"]], [0.3, 0.14, 0.18, 0.14, 0.12, 0.12], hl=[1])
    FIG("timing", "g_timing", "Welch t for the two decapsulation experiments (five thresholds each, two runs); the dashed lines mark |t| = 4.5. [M]")
    P("Result. Experiment 0 shows no value beyond ±2.93 in either run. The positive control exceeds 10,000 after cropping, so the instrument can see a gross leak. Experiment 1 is <b>unresolved</b>: the cropped-at-median value is −10.45 and −4.69, the same sign in both runs, while the uncropped and the other cropped values are small. Possible causes are timer quantisation at the median on a virtual machine (the time-stamp counter ticks at a rate unrelated to core cycles and the absolute medians moved between 17.8k and 22.3k ticks between experiments), a difference in the invalid-ciphertext path that is real but tiny, or noise. The test cannot tell them apart. <b>Absence of evidence in experiment 0 is not a proof of constant time</b>, and experiment 1 must be repeated on a quiet bare-metal host before any statement about the implicit-rejection path is made (Section 10).")
    BOX("A confound that produced false positives [M]", ["The first version of the test generated the fresh ciphertext (an encapsulation or a random draw) inside the measurement loop, immediately before timing, for one class only, and passed the ciphertext at a different address each time. It reported |t| up to 37.9 for the valid-ciphertext comparison and −32.2 for the invalid one, with t values that changed sign between runs. Moving all input generation out of the timed loop and copying every input into one aligned, warm buffer before timing removed the effect (|t| ≤ 2.93 in experiment 0). The lesson is methodological: a leakage test is only as good as the symmetry of everything around the timed call, and a headline t-statistic from an asymmetric harness is not evidence about the algorithm."], fc=OT, ec=OCH)
    H2("8.3 Matching mitigations to the environment")
    TBL("env", "Mitigation priority by deployment environment. [I, built on C]", ["Environment", "Main threat", "Priority", "Cost signal"], [
        ["Cloud server, remote clients", "Remote timing", "Constant-time code and a continuous leakage test in CI; no masking", "None at runtime"],
        ["Shared host (co-tenant)", "Cache and timing", "Constant-time code plus core pinning or dedicated hosts", "Lower density"],
        ["Edge gateway", "Timing; limited physical access", "Constant-time code; tamper evidence", "None"],
        ["IoT microcontroller with physical access", "Power, EM and faults", "Masked decapsulation, double-check, glitch detection", "Masking: about 3.5× decapsulation cycles on Cortex-M4F [[bos21]]; 5.3 ms to 18.5 ms at an assumed 168 MHz [A, I]"]], [0.22, 0.2, 0.34, 0.24])
    P("The cost signal is the reason not to apply the strongest protection everywhere: masking a server-side decapsulation would multiply its cost without addressing a threat that a remote adversary does not have, while omitting it on a device in a hostile physical environment leaves the most practical attacks open.")

def decision():
    H1("9. Deployment Decisions")
    TBL("dec", "Decision matrix drawn from Sections 3–8. Each row is an analytical or illustrative recommendation, not a measured optimum. [A, I]", ["Scenario", "Key exchange", "Authentication chain", "Resumption / 0-RTT", "Watch for"], [
        ["Public web or CDN over QUIC", "X25519MLKEM768 now", "Classical chain; PQ chain only after the 7,200 B budget is addressed", "Resumption yes; 0-RTT for GET only with shared anti-replay", "Two-datagram ClientHello handling in routers and load balancers"],
        ["API with state-changing requests", "Hybrid", "Classical now", "No 0-RTT; resumption with psk_dhe_ke", "Replay of non-idempotent requests"],
        ["Mobile or LTE-M / NB-IoT client", "Hybrid", "Classical", "Resumption as the default path", "Bytes per handshake (hybrid resumed still about 3 kB)"],
        ["LoRaWAN device", "No TLS; symmetric session keys", "n/a", "n/a", "Backhaul and application servers carry the hybrid exchange"],
        ["Satellite terminal (GEO/MEO)", "Hybrid", "Classical or one short chain", "0-RTT for safe requests; resumption", "Round trips, not bytes"],
        ["Server at 100,000 handshakes/s", "Hybrid", "Classical", "Resumption to recover about 11–16% of server CPU", "About +8 cores and +1.8 Gbit/s against X25519"],
        ["Microcontroller with physical access", "Hybrid with masked ML-KEM", "Pre-provisioned keys where possible", "Resumption", "RAM, 18.5 ms masked decapsulation (assumed clock)"]], [0.2, 0.15, 0.2, 0.24, 0.21])

def gaps():
    H1("10. Gaps That Need Later Network or Hardware Measurement")
    P("These are the questions this paper cannot answer because the work was done in memory on one virtual machine. Each names the instrument that would answer it. None of them is answered by a model.")
    TBL("gaps", "Measurement gaps. Identifiers G1–G12 are referenced in Appendix E.", ["ID", "Gap", "Instrument needed", "Which result it would test"], [
        ["G1", "Real QUIC stacks: whether the two-datagram hybrid ClientHello is handled by servers, load balancers and routing that parse the first datagram", "Interop run against several QUIC servers and a packet capture", "Section 3.2"],
        ["G2", "Round-trip, loss and queueing effects on handshake time", "Emulated (netem) and real WAN paths with loss", "Tables {T:rounds}, {T:ttfb}"],
        ["G3", "ML-DSA sign and verify CPU and a real PQ certificate chain through a QUIC server", "Native ML-DSA in the TLS stack; chain-in-the-loop test", "Section 4, Section 7"],
        ["G4", "Effect of certificate compression, certificate-count limits and extra client padding on the amplification budget", "A/B test on a QUIC server", "Section 4"],
        ["G5", "Cortex-M4 and ESP32 cycles, RAM, energy and total handshake time for the hybrid group", "Hardware benchmark with a cycle counter and a power meter", "Section 6.5"],
        ["G6", "LoRaWAN, NB-IoT, LTE-M handshake time and energy", "Radio testbed or an operator network", "Section 6.2–6.3"],
        ["G7", "Satellite RTT, loss and handshake time for LEO, MEO, GEO", "Terminal measurements on live links", "Section 6.4"],
        ["G8", "100,000 handshakes/s on a real NIC and kernel with multiple cores", "Load generator and a multi-core server", "Section 7"],
        ["G9", "0-RTT replay across a server fleet and after restart; client-bound and single-use tickets", "Multi-node replay test", "Section 5.3"],
        ["G10", "Side channels on bare metal: repeat of Study J (including the invalid-ciphertext path), power, EM, fault injection", "Quiet host, oscilloscope, glitcher", "Section 8"],
        ["G11", "Middlebox and proxy behaviour with the larger ClientHello over TCP and UDP", "Path survey", "Section 3.2"],
        ["G12", "Between-session variation of the CPU delta (Part I +72 µs; reruns +124 to +196 µs)", "Repeated sessions on dedicated hardware", "Section 2, Section 5.1"]], [0.07, 0.4, 0.3, 0.23])

def validity():
    H1("11. Threats to Validity")
    BL(["<b>Between-session drift.</b> The same harness gave a hybrid delta of +72 µs (Part I), +124 and +157 µs (rerun) and +176 to +196 µs (Study E with tickets). Only within-study contrasts are used; absolute numbers are not comparable across sessions.",
        "<b>In-memory transport.</b> No kernel, NIC, scheduler or network. CPU figures are library time.",
        "<b>One virtual machine</b> (two vCPU, shared host). Timing tests and CPU figures are exposed to noisy neighbours; the time-stamp counter is not core cycles.",
        "<b>ECDSA test certificate only.</b> Post-quantum signatures are modelled by size, not measured.",
        "<b>Model assumptions.</b> Eight-byte connection IDs, a 2-byte packet number, one record per TLS message, 47 B of framing per packet, address validation after one round trip. Different choices move the numbers by a few percent but not the ordering of {T:rounds}.",
        "<b>Round-trip times and orbit altitudes</b> for the satellite classes are assumed or recalled.",
        "<b>Cited facts</b> not re-fetched are tier R in Appendix B. The search quota was exhausted during verification; several records were located but their text not re-read.",
        "<b>Not replicated or peer reviewed.</b>"])

def conclusion():
    H1("12. Conclusion")
    P("Moving the hybrid group from TLS over TCP to QUIC does not cost a round trip for the key share: the larger ClientHello occupies two Initial datagrams and thereby doubles the server's pre-validation budget. The post-quantum <i>certificates</i> are the problem, and over QUIC they bite earlier than over TCP because the 7,200 B budget is lower than IW10; QUIC remains one round trip ahead overall. Resumption is the main lever, cutting hybrid CPU by about a third while the bytes drop only 12% under psk_dhe_ke. 0-RTT removes a round trip on long paths and should be restricted to idempotent requests, with the loss of forward secrecy for early data and replay protection that is shared across the fleet; the replay experiment shows both the protection and its per-process limit. On constrained links the answer depends on the technology: LoRaWAN does not run this handshake at all, NB-IoT can carry it with resumption, LTE-M and satellite links are limited by round trips, and microcontrollers need protected implementations whose cost is a factor of about 3.5. Side-channel defences should follow the threat, and the timing test shows that a harness can create a leak that is not there. Every environment-specific claim above is analytical or illustrative until the measurements in Section 10 are made.")

def references():
    H1("References")
    for k, n in sorted(CN.items(), key=lambda x: x[1]):
        story.append(Paragraph("[%d] %s" % (n, REFS[k][0]), sRef))

def appA():
    H1p("Appendix A — Reproducibility and Raw Statistics")
    P("The harnesses and per-handshake records are in QuantGuard_Part_II_measurement_artifacts.zip delivered with this paper. No public repository was supplied for Part II; none is cited [TBD-1]. The Part I build of liboqs and oqs-provider was reused [[liboqs]].")
    CODE(["export OPENSSL_MODULES=<oqs-provider lib> LD_LIBRARY_PATH=<liboqs lib> OPENSSL_CONF=oqs.cnf",
          "gcc -O2 -o hs3 hs3.c -lssl -lcrypto        # Study E: full / resumed / 0-RTT, in-memory BIOs",
          "./hs3 X25519MLKEM768 3000 E_X25519MLKEM768_r1.csv      # x3 runs, x2 groups",
          "gcc -O2 -o replay replay.c -lssl -lcrypto  # Study F",
          "./replay X25519MLKEM768 10",
          "gcc -O2 -mavx2 -o dud dud.c -loqs -lm      # Study J (liboqs built without AVX2 code paths)",
          "taskset -c 1 ./dud 200000                  # 2 runs",
          "python3 p2model.py                         # QUIC, link, satellite, capacity models -> out/p2.json",
          "python3 figs_p2.py                         # figures"])
    P("Machine: two-vCPU KVM Xeon 2.10 GHz, Ubuntu 24.04, OpenSSL 3.0.13. Part I statistics quoted from Part I and consistent with the planning note: X25519 598 µs (p5–p95 476–984), ML-KEM-768 477 µs (415–768), hybrid 670 µs (575–1,134); probability of superiority 0.71. Study E per-run medians (µs, client + server): X25519 full 650.1 / 670.8 / 676.5, resumed 375.8 / 386.5 / 384.2, 0-RTT 406.3 / 419.2 / 416.5; hybrid full 826.8 / 846.8 / 872.5, resumed 536.6 / 547.2 / 561.8, 0-RTT 574.4 / 586.4 / 599.0. Study E bootstrap intervals for the per-run hybrid delta (full): 171–183, 171–180, 190–202 µs.")

def appB():
    H1p("Appendix B — Reference Verification Status")
    P("Tier B: a record was located by search or fetch in this session, and where noted the page was read. Tier R: a standard work recalled from memory, not re-fetched; believed correct, to be checked before submission. Tier S: same author. The search quota ran out during verification, so several tier-B entries are records located but not read.")
    rows = []
    for k, n in sorted(CN.items(), key=lambda x: x[1]):
        t = re.sub(r"<[^>]+>", "", REFS[k][0]).replace("&amp;", "and")
        rows.append(["[%d]" % n, t[:74] + ("…" if len(t) > 74 else ""), REFS[k][1]])
    TBL("refstat", "Verification tier of each cited reference.", ["#", "Reference (shortened)", "Tier"], rows, [0.07, 0.83, 0.1])

def appC():
    H1p("Appendix C — Reconciliation with the Supplied Planning Note")
    P("The planning note (outline option with about 40 pages) contained numbers that disagree with Part I and with the measurements. Part I and Part II measurements govern; the corrections are recorded so that nothing is silently changed.")
    TBL("recon", "Items of the planning note and their resolution.", ["Planning-note item", "Problem", "Resolution here"], [
        ["Client flight X25519 = 1,379 B (measured); hybrid = 2,555 B", "1,379 B is the <i>hybrid</i> client flight. X25519 is 203 B; 2,555 B double-counts the +1,176 B delta", "203 B → 1,379 B (Δ +1,176 B) as in Part I ({T:inputs})"],
        ["Server flight X25519 = 1,845 B; hybrid = 2,932 B", "1,845 B is the hybrid server flight with an ECDSA leaf; X25519 is 758 B; 2,932 B double-counts", "758 B → 1,845 B (Δ +1,087 B)"],
        ["Totals 3,224 B and 5,487 B", "Follow from the two items above", "Dropped. Part I totals: X25519 1,041 B, hybrid 3,304 B (full handshake incl. 80 B client Finished flight)"],
        ["MSS 1,460 B; IW10 14,600 B", "Part I uses 1,448 B (timestamps); 1,460 is a sensitivity case", "MSS 1,448 B, IW10 14,480 B; 14,600 B reported as sensitivity"],
        ["MSS source: RFC 879 and RFC 8200", "These define MSS semantics; the value 1,448 follows from 1,500 − 20 − 20 − 12", "Derivation stated in {T:conv}"],
        ["P(hybrid > X25519) = 0.71 'means 71% of hybrid handshakes are slower'", "It is the probability of superiority for a random pair", "Wording corrected ({T:inputs})"],
        ["0-RTT saves 95% of CPU", "Not supported: measured saving is 31% (0-RTT) and 35% (resumed)", "{T:E}"],
        ["Hybrid CPU +72 µs treated as fixed", "Same-harness rerun gave +124 and +157 µs", "Range stated; Section 2, Section 11"],
        ["Montgomery ladder as the power-analysis defence", "The ladder is a regular schedule (timing and simple power); differential power analysis needs masking or blinding", "{T:sc}"],
        ["'No tables in ML-KEM' for the cache axis", "Twiddle-factor tables exist; they are indexed by public counters", "{T:sc}; compiled output must be checked"],
        ["QUIC: Initial ≥ 1,200 B, 3× limit, two Initial packets", "Correct; the server budget becomes 7,200 B, not an extra round trip", "Section 3"]], [0.3, 0.38, 0.32])

def appD():
    H1p("Appendix D — Figure Provenance")
    P("The planning note lists four figures (TLS 1.3 versus QUIC wire size, a constrained-network matrix, a latency / 0-RTT figure and a side-channel risk profile). They were not available as editable data in this session, so each concept was redrawn from the models and measurements below.")
    TBL("figs", "Figures, labels and data sources.", ["Figure", "Label", "Data and script"], [
        ["{F:quic}", "[A]", "p2model.py quic_pk, quic_rounds; figs_p2.py"],
        ["{F:resume}", "[M]", "Study E, tls/res2/E_*.csv"],
        ["{F:ttfb}", "[A, I]", "p2model.py ttfb; assumed RTTs"],
        ["{F:replay}", "[M]", "Study F, tls/res2/F_replay_*.txt"],
        ["{F:constr}", "[A; C]", "p2model.py lora, nb; sources in Section 6"],
        ["{F:cap}", "[M → A]", "Study E server CPU; p2model.py cap, bw"],
        ["{F:side}", "[C, I]", "Literature in Section 8; ranking is judgement"],
        ["{F:timing}", "[M]", "Study J, tls/res2/J_dudect_run*.txt"]], [0.14, 0.14, 0.72])

def appE():
    H1p("Appendix E — Open Items for the Author")
    P("Items marked [TBD-n] cannot be settled from the material supplied. G-identifiers refer to {T:gaps}.")
    TBL("tbd", "Open items.", ["ID", "Item", "Why it is open"], [
        ["TBD-1", "Repository URL and licence for Part II; whether to place the artifact archive on the Zenodo record 10.5281/zenodo.24807085.", "None supplied; none stated."],
        ["TBD-2", "QUIC stack and test servers for G1, G3, G4.", "Choice of implementations is the author's."],
        ["TBD-3", "Access to Cortex-M4 and ESP32 boards, a power meter and a radio testbed (G5, G6).", "Hardware not available here."],
        ["TBD-4", "Satellite terminal access for G7 and the real RTT distribution per orbit class.", "Not available here."],
        ["TBD-5", "Acceptable thresholds: handshake p95 on constrained links, 0-RTT policy by endpoint, CPU headroom for 100,000/s.", "Organisation-specific."],
        ["TBD-6", "A shared anti-replay design for the fleet (G9).", "Depends on the deployment."],
        ["TBD-7", "Re-check of the tier-R references and of the unread tier-B records before submission.", "Search quota ended during verification (Appendix B)."],
        ["TBD-8", "A quiet bare-metal repeat of Study J experiment 1 (G10) and repeated sessions for the CPU delta (G12).", "Not performed here."]], [0.1, 0.55, 0.35])
