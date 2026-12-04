from p2_base import *
import json
D = json.load(open("/home/claude/qg/out/p2.json"))
E = D["E"]
def mean(g, m, f="tot"): return sum(E[g][m][f]) / 3
def f0(x): return "%d" % round(x)
def comma(x): return format(int(round(x)), ",")

def cover():
    st = S("t", fontName="DV-B", fontSize=18, leading=23, alignment=TA_CENTER, textColor=NAVY, spaceAfter=8)
    c = S("c", alignment=TA_CENTER, fontSize=9, leading=13, spaceAfter=2)
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Post-Quantum Transition in TLS 1.3 and QUIC: A Measurement-Driven Performance Analysis", st))
    story.append(Paragraph("QuantGuard, Part II — extension of Part I with QUIC, resumption and 0-RTT, constrained and long-delay networks, and side channels", S("sub", alignment=TA_CENTER, fontSize=10, textColor=GREY, spaceAfter=10)))
    story.append(Table([[""]], colWidths=[40 * mm], rowHeights=[1], hAlign="CENTER", style=[("LINEABOVE", (0, 0), (-1, 0), 1.4, NAVY)]))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Samir Baladi</b>", S("a", alignment=TA_CENTER, fontSize=11, spaceAfter=2)))
    story.append(Paragraph("Principal Investigator, Author", c))
    story.append(Paragraph("Ronin Institute / Rite of Renaissance", c))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Research Area — Post-Quantum Cryptography / Network Security / Protocol Performance", c))
    story.append(Paragraph("Project: QuantGuard · Part II DOI: %s" % DOI, c))
    story.append(Paragraph("Part I: https://doi.org/10.5281/zenodo.24766430", c))
    story.append(Paragraph("ORCID: 0009-0003-8903-0029 · gitdeeper@gmail.com", c))
    story.append(Paragraph("Version 0.1.0 (working draft) · December 2026", c))
    story.append(Spacer(1, 8))
    bx = Table([[Paragraph("<i><b>Status:</b> working draft. Every table, figure and headline number carries one of four labels: <b>[M]</b> measured by code run for this paper, <b>[A]</b> analytical (computed from published sizes or from [M] values with a stated model), <b>[I]</b> illustrative (stated assumptions, not data about any real network), <b>[C]</b> cited from the literature or a standard. <b>No analytical or illustrative value in this paper is a network or hardware measurement.</b> There was no real network, no microcontroller and no satellite link in this work; Section 10 lists what that leaves open.</i>", S("st", fontSize=8.3, leading=12))]],
               colWidths=[FW], style=[("BOX", (0, 0), (-1, -1), 0.6, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)])
    story.append(bx); story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Abstract</b>", S("ab", alignment=TA_CENTER, fontSize=10.5, spaceAfter=4)))
    ab = ("Part I measured the cost of the hybrid key-exchange group X25519MLKEM768 in TLS 1.3 over a TCP-style transport: +1,176 B and +1,087 B in the client and server flights and a median +72 µs of CPU in one measurement session. "
          "Part II asks what changes when the same group runs over QUIC, under resumption and 0-RTT, on constrained or long-delay links, at server scale, and against side-channel attackers. "
          "<b>[A]</b> Under RFC 9000 the 1,374 B hybrid ClientHello no longer fits one 1,200 B Initial datagram. It occupies two, which raises the server's pre-validation budget from 3,600 B to 7,200 B, so the hybrid key share by itself costs no extra round trip. "
          "Post-quantum certificate chains do: an ML-DSA-44 chain of two certificates (12.2 kB in QUIC) fits the TCP initial window of 14,480 B but not the QUIC budget, so over QUIC it needs one more round trip than over TCP. QUIC still saves one round trip overall. "
          "<b>[M]</b> In 3 × 3,000 in-memory handshakes per group, resumption cut combined CPU from about 849 µs to about 549 µs for the hybrid group, but because the key share is still sent under psk_dhe_ke it saved only 12% of the bytes (3,396 B to 2,974 B). "
          "A byte-identical replay of a recorded 0-RTT flight was accepted 10 of 10 times with anti-replay disabled and 0 of 10 times with OpenSSL's default; replay protection that is local to one process does not cover a server fleet. "
          "A dudect-style timing test of ML-KEM-768 decapsulation found no consistent leakage in the valid-ciphertext experiment, left one invalid-ciphertext result unresolved, and showed how an input-generation confound produces false positives. "
          "<b>[A]</b> At 100,000 new handshakes per second the hybrid group needs about 30 server core-equivalents against about 22 for X25519 on this machine class, and about 2.7 Gbit/s of handshake traffic against 0.9. "
          "<b>[A]</b> A full hybrid handshake is infeasible on LoRaWAN, conditional on NB-IoT, and RTT-bound but feasible on LTE-M and satellite links. "
          "Limits: one two-core virtual machine, in-memory transport, no QUIC stack, no microcontroller measurement, and absolute CPU figures that drifted between sessions. The draft claim of a 95% CPU saving from 0-RTT was not reproduced; the measured saving is 31–35%.")
    story.append(Paragraph(ab, S("abt", fontSize=8.5, leading=12.3)))
    story.append(Paragraph("<b>Keywords:</b> <i>post-quantum cryptography; X25519MLKEM768; TLS 1.3; QUIC; 0-RTT; anti-amplification; constrained networks; side channels.</i>", S("kw", fontSize=8.6, leading=12.4, spaceBefore=4)))
    story.append(NextPageTemplate("body")); story.append(PageBreak())

def toc(order):
    story.append(Paragraph("<b>Table of Contents</b>", S("tc", fontName="DV-B", fontSize=13, spaceAfter=6, alignment=TA_LEFT)))
    rows = [[Paragraph(sub(t), sCell), Paragraph(str(PAGES.get(t, "–")), S("pn", fontSize=7.9, leading=10.6, alignment=TA_CENTER, spaceAfter=0))] for t in order]
    story.append(Table(rows, colWidths=[FW - 16 * mm, 16 * mm], style=[("GRID", (0, 0), (-1, -1), 0.4, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 5), ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6)]))
    story.append(Spacer(1, 8))
    BOX("Evidentiary labels (same as Part I)", ["<b>[M] measured</b> — produced by running code for this paper (Studies E, F, J; Appendix A). <b>[A] analytical</b> — computed from published sizes or from [M] values with a stated model. <b>[I] illustrative</b> — built on written-down assumptions; not data about any real network. <b>[C] cited</b> — taken from a source in the reference list or a standard."], fc=OT, ec=OCH)
    TBL("conv", "Terminology carried over from Part I.", ["Term", "Meaning"], [
        ["X25519MLKEM768", "TLS 1.3 hybrid group: an X25519 exchange and an ML-KEM-768 encapsulation; the two shared secrets are concatenated into one key schedule [[rfc10024]]."],
        ["HRR", "HelloRetryRequest: the server rejects the client's key share and asks for another group, costing one round trip."],
        ["CBOM", "Cryptographic bill of materials: the inventory of algorithms and where they are used."],
        ["MSS / IW", "TCP maximum segment size (1,448 B in Part I: 1,500 − 20 − 20 − 12 for timestamps) and initial window (IW10 = 10 × MSS = 14,480 B) [[rfc6928]]."],
        ["Flight", "The bytes one side sends before it must wait for the peer."],
        ["TTFB", "Time to first response byte, counted in round trips from the first packet the client sends."]], [0.2, 0.8])

def intro():
    H1("1. Introduction")
    P("Part I [[partI]] established, for TLS 1.3 over a TCP-like transport, what the hybrid group X25519MLKEM768 costs on the wire and in CPU, and where it can create an extra round trip. The deployed internet is moving to that group: a large share of human-initiated traffic to one large provider already negotiates it, while no public post-quantum certificate is in use [[cloudflare]]; NIST's transition guidance sets the longer-term deadlines [[ir8547]]. Three questions follow from Part I and are not answered by it.")
    NL(["<b>Transport.</b> QUIC [[rfc9000]] carries TLS 1.3 [[rfc9001]] over UDP with its own packet-size and anti-amplification rules. Does the 1,176 B larger ClientHello fit, and does it cost a round trip?",
        "<b>Cost distribution.</b> Resumption and 0-RTT remove certificate work and, under one resumption mode, the key exchange. What do they save, what do they give up, and what is replayable?",
        "<b>Environment.</b> Which of the following can carry the hybrid handshake: microcontrollers, LoRaWAN, NB-IoT, LTE-M, satellite links of three orbit classes, and servers at 100,000 handshakes per second? Which side-channel defences go with each?"])
    H2("1.1 Contributions")
    BL(["<b>[A]</b> An exact QUIC packetisation model for the hybrid ClientHello and for PQ certificate chains, with a round-based simulation of the anti-amplification and congestion limits (Sections 3–4).",
        "<b>[M]</b> Study E: CPU and bytes of full, resumed and 0-RTT handshakes for X25519 and X25519MLKEM768, three runs of 3,000 handshakes each (Section 5).",
        "<b>[M]</b> Study F: a replay of recorded 0-RTT flights against three server configurations (Section 5.3).",
        "<b>[M]</b> Study J: a dudect-style timing test of ML-KEM-768 decapsulation with a positive control and a documented confound (Section 8.2).",
        "<b>[A, C]</b> Feasibility and cost models for constrained and long-delay networks and for 100,000 handshakes per second (Sections 6–7), and a side-channel matrix tied to deployment environments (Section 8).",
        "Section 10 and Appendix E: what still needs a network or hardware measurement."])
    H2("1.2 What this paper does not claim")
    P("It does not report a QUIC implementation, a network measurement, a microcontroller benchmark or a satellite experiment. Quantities for those environments are analytical lower bounds or illustrative scenarios and are labelled as such. Round-trip times for the satellite classes in {T:ttfb} are assumptions [I]; the propagation lower bounds in {T:sat} are [A]. Cited figures are quoted from sources read in this session or flagged as recalled (Appendix B).")

def recap():
    H1("2. Part I Inputs Used Here")
    P("Part II builds on the Part I measurements and models without changing them. {T:inputs} lists the numbers that every later section uses. They come from Part I [[partI]]; the flight sizes are the TLS record bytes of an in-memory handshake with an ECDSA P-256 test certificate (one 386 B leaf).")
    TBL("inputs", "Part I quantities used in Part II. Origin: Part I [M] unless marked [A].", ["Quantity", "Value", "Label"], [
        ["Client flight, X25519 / X25519MLKEM768", "203 B / 1,379 B (Δ +1,176 B); the ClientHello message is the record minus 5 B: 198 B / 1,374 B", "[M]"],
        ["Server flight, X25519 / X25519MLKEM768 (ECDSA leaf)", "758 B / 1,845 B (Δ +1,087 B)", "[M]"],
        ["Combined handshake CPU, X25519 / hybrid (median)", "598 µs / 670 µs; Δ +72 µs, 95% bootstrap interval 71–74 µs; per-round deltas 30–92 µs", "[M]"],
        ["Probability of superiority, hybrid slower than X25519", "0.71 (probability for a random pair, not the share of handshakes that are slower)", "[M]"],
        ["MSS; IW10", "1,448 B; 14,480 B (with MSS 1,460: 14,600 B)", "[A]"],
        ["ML-DSA-65 chain, two certificates; server flight (sizes from FIPS 204 [[fips204]])", "15,721 B (> IW10); 1 cert 10,206 B", "[A]"],
        ["Certificate model", "386 + (pk − 65) + (sig − 72) B; ML-DSA-44/65/87 leaf 3,981 / 5,510 / 7,468 B", "[A]"],
        ["Hybrid security bound", "Adv_Hyb ≲ min{Adv_classical, Adv_PQ} + Adv_KDF (a sum is wrong)", "[A]"]], [0.38, 0.52, 0.1])
    P("One caution applies to every absolute CPU value in this paper. A rerun of the unchanged Part I harness on the same machine during this work gave a combined hybrid-over-X25519 delta of +124 µs and +157 µs (two runs of 3,000), not +72 µs. Between-session drift on a shared virtual machine is therefore larger than the within-session interval of Part I suggests, and Part II uses within-study contrasts only (Section 5.1, Section 11).")

def quic():
    H1("3. QUIC: Packetisation of the Hybrid Handshake")
    H2("3.1 Rules that decide the budget")
    P("QUIC [[rfc9000]] puts TLS handshake messages in CRYPTO frames inside Initial, Handshake and 1-RTT packets [[rfc9001]]. Four rules matter here [C].")
    BL(["A client MUST expand every UDP datagram that carries an Initial packet to at least 1,200 B with padding (RFC 9000 §8.1, text read in this session). A server must do the same for datagrams carrying ack-eliciting Initial packets (§14.1, recalled).",
        "Until the client's address is validated, a server MUST NOT send more than three times the bytes it has received from that address (RFC 9000 §8, §8.1, text read).",
        "A ClientHello larger than one packet is carried in several CRYPTO frames across several Initial packets; each Initial datagram is again at least 1,200 B.",
        "The initial congestion window is ten times the maximum datagram size, capped at the larger of 14,720 B and twice the datagram size [[rfc9002]] (read in this session). With a 1,200 B datagram this is min(12,000, max(14,720, 2,400)) = 12,000 B."])
    H2("3.2 The hybrid ClientHello needs two datagrams")
    q = D["quic_pk"]
    P("Assume an 8-byte destination and source connection ID, no token, and a 2-byte packet number [I]. The Initial long header is %d B, the AEAD tag 16 B and the CRYPTO frame header 4 B, so one 1,200 B datagram carries %d B of ClientHello. The X25519-only ClientHello (198 B) fits in one datagram. The hybrid ClientHello (1,374 B, Part I flight minus the 5 B TLS record header) does not: it splits into %d B and 222 B across two Initial packets in two datagrams, each padded to 1,200 B. The client therefore sends 2,400 B and the server's pre-validation budget becomes 7,200 B instead of 3,600 B {F:quic}." % (q["hdr"], q["cap1"], q["cap1"]))
    TBL("pk", "ClientHello packetisation under RFC 9000. Assumptions in the text. [A]", ["Group", "ClientHello (B)", "Initial datagrams", "Client bytes sent", "Server budget before validation"], [
        ["X25519", "198", "1", "1,200", "3,600 B"],
        ["X25519MLKEM768", "1,374", "2", "2,400", "7,200 B"],
        ["X25519MLKEM768, resumed (Study E, ticket in ClientHello)", "≈1,470", "2", "2,400", "7,200 B"],
        ["X25519, resumed", "≈295", "1", "1,200", "3,600 B"]], [0.38, 0.14, 0.14, 0.15, 0.19])
    P("Two consequences follow. First, the larger ClientHello does not create an extra round trip; it pays 1,200 B of padding and one extra datagram on the uplink, and it enlarges the server's budget. Second, a server or middlebox that parses only the first Initial datagram cannot read the whole ClientHello; implementations that route on the server name must reassemble across datagrams. Informal reports of routing and middlebox problems with the larger post-quantum ClientHello turned up in searches (an SNI-routing proxy, home routers); they concern TLS over TCP, were not verified, and are not cited, so this paper takes no position on QUIC-specific breakage rates (Section 10).")
    FIG("quic", "g_quic", "Left: client first flight and the resulting server budget. Right: modelled server handshake flight in QUIC for ECDSA and ML-DSA chains against the 7.2 kB budget and the 12 kB initial window. [A]")
    H2("3.3 Server flight in QUIC")
    P("QUIC removes the 5 B record header, the 1 B inner content type and the change-cipher-spec record of TLS over TCP, and adds a long header and a 16 B tag to every packet. The model takes the Part I server flight S, subtracts 99 B of record framing (one record per message, a stated assumption), and adds 47 B per packet of about 1,100 B payload [I]. For the ECDSA case the result (1,840 B) is within 0.3% of the TCP figure, so QUIC framing does not change the picture for classical chains; for ML-DSA chains it adds 3–4%.")
