<div align="center">

# QuantGuard

### A Measurement-Driven Research Framework for Post-Quantum Cryptographic Transition

*Assessment, monitoring and protection against quantum-computing threats, anchored in reproducible TLS 1.3 and QUIC measurements, side-channel testing, crypto-agile architecture and the Mosca margin.*

[![Version](https://img.shields.io/badge/Version-0.2.0-blue)](CHANGELOG.md)
[![PyPI](https://img.shields.io/pypi/v/pqguard?color=gold&label=PyPI)](https://pypi.org/project/pqguard/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://python.org)
[![Zenodo Part I](https://img.shields.io/badge/Zenodo%20Part%20I-10.5281%2Fzenodo.24766430-blue)](https://doi.org/10.5281/zenodo.24766430)
[![Zenodo Part II](https://img.shields.io/badge/Zenodo%20Part%20II-10.5281%2Fzenodo.24807085-blue)](https://doi.org/10.5281/zenodo.24807085)
[![OSF DOI](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2FW4S7Y-green)](https://doi.org/10.17605/OSF.IO/W4S7Y)
[![Figshare DOI](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35203780-blue)](https://doi.org/10.6084/m9.figshare.35203780)
[![Tests](https://img.shields.io/badge/tests-108%20passed-brightgreen)](#testing-and-verification)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Status](https://img.shields.io/badge/Status-Research%20Draft%20v0.2.0-orange)](PROJECT_STATUS.md)

[Website (primary)](https://gitdeeper16.github.io/QuantGuard/) · [Website (backup)](https://quantguard.netlify.app/) ·
[Paper Part I (PDF)](docs/manuscript/QuantGuard_Research_Paper_v0.1.0.pdf) ·
[Paper Part II (PDF)](docs/manuscript/QuantGuard_Research_Paper_v0.2.0.pdf) ·
[Zenodo I](https://doi.org/10.5281/zenodo.24766430) ·
[Zenodo II](https://doi.org/10.5281/zenodo.24807085) ·
[OSF](https://doi.org/10.17605/OSF.IO/W4S7Y) ·
[Figshare](https://doi.org/10.6084/m9.figshare.35203780) ·
[PyPI](https://pypi.org/project/pqguard/)

</div>

---

> [!IMPORTANT]
> **Status (v0.2.0):** two working research papers (December 2026): **Part I** (TLS 1.3 handshake measurements) and **Part II** (QUIC, 0-RTT, constrained networks, side channels). They contain reproducible measurements, a corrected hybrid-security bound, an analytical wire-size model, two case studies, and **108 automated tests passing** (53 Part I + 55 Part II).
>
> **What does not exist yet:** peer review, independent replication, network-level measurements, or ML-DSA authentication measurements. The project is **review-first**: design, documentation and measurement precede any integrated implementation, and new implementation remains unauthorized until Protocol v0.2 is published.
>
> **Decision: (E) Under Review.** The final verdict on the deployment-readiness of hybrid key exchange at scale is still being prepared.

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Research questions](#research-questions)
- [Scope](#scope)
- [Five research axes](#five-research-axes)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Evidentiary labels](#evidentiary-labels)
- [Key findings, Part I](#key-findings-part-i)
- [Key findings, Part II](#key-findings-part-ii)
- [Methodological choices](#methodological-choices)
- [Experimental programme](#experimental-programme)
- [Figures](#figures)
- [Installation](#installation)
- [Quickstart](#quickstart)
- [Command-line interface](#command-line-interface)
- [Features](#features)
- [Repository structure](#repository-structure)
- [Testing and verification](#testing-and-verification)
- [What this repository does not claim](#what-this-repository-does-not-claim)
- [Threats to validity](#threats-to-validity)
- [Related work](#related-work)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**QuantGuard** studies how systems can be **assessed, monitored and protected** against quantum-computing threats, with a specific focus on the **post-quantum transition of key establishment** in TLS 1.3 and QUIC.

Classical public-key cryptography (RSA, ECC, finite-field DH) is broken by Shor's algorithm on a sufficiently large fault-tolerant quantum computer. The **harvest-now-decrypt-later (HNDL)** threat makes the question urgent today: adversaries record encrypted traffic and decrypt it once a cryptographically relevant quantum computer (CRQC) exists. **Hybrid key exchange**, which combines a classical primitive (X25519) with a post-quantum KEM (ML-KEM-768), is the deployed response, standardized as the TLS group `X25519MLKEM768` (RFC 10024).

> **QuantGuard does not propose a new cryptographic primitive.** It treats a fixed set of existing primitives (X25519, ML-KEM-768, X25519MLKEM768) as objects whose *measured costs and guarantees* are audited.

The project is organized in two parts.

**Part I: TLS 1.3 handshake measurements (v0.1.0)**

1. **What hybrid actually guarantees:** a minimum bound, not a sum (paper §3.3).
2. **What it costs:** CPU, bytes and flights, measured rather than estimated.
3. **How to deploy it safely:** crypto-agile architecture and negotiation behavior.
4. **When to migrate:** the Mosca margin and data-class prioritization.

**Part II: QUIC, 0-RTT, constrained networks, side channels (v0.2.0)**

5. **What resumption and 0-RTT actually save:** CPU and bytes, measured.
6. **Whether 0-RTT replay is safe:** measured with anti-replay ON/OFF.
7. **What QUIC's anti-amplification costs for PQ chains:** analytical model.
8. **Whether ML-KEM decapsulation leaks timing:** dudect-style test.

> [!NOTE]
> Figures carry evidentiary labels (see [Evidentiary labels](#evidentiary-labels)). The figures in `figures/conceptual/` are **illustrative [I]** unless a caption says otherwise. The eight figures in `figures/Part_II/` are **measured, analytical or illustrative as labelled in each caption**, not all [M]. Executed measurements are in `measurements/`.

## Central question

> What does a hybrid combiner actually guarantee, what does it cost in a real TLS 1.3 handshake, and how should a system decide when to migrate?

**Sub-question:** can a crypto-agile architecture keep the cost of the *next* algorithm change low, even if the current hybrid choice is later revised?

| # | Component | Focus | Status |
|:-:|---|---|:-:|
| 1 | **Hybrid-security bound** | What does `Adv_Hyb ≤ min{Adv_cl, Adv_pq} + Adv_KDF` actually promise? | ✅ Corrected (paper Eq. 4) |
| 2 | **Measured cost** | Marginal CPU, bytes and flights for `X25519MLKEM768` in TLS 1.3 | ✅ Measured (Study B, 30k handshakes) |
| 3 | **Negotiation behavior** | When does the hybrid cost an extra round trip (HRR)? | ✅ Measured (Study C, 6 scenarios) |
| 4 | **Migration timing** | Mosca margin, capacity planning, data-class ranking | ✅ Analytical (Study D) |
| 5 | **Resumption and 0-RTT** | What does resumption save? What does 0-RTT add? | ✅ Measured (Study E, 27k handshakes) |
| 6 | **0-RTT replay** | Is anti-replay effective? | ✅ Measured (Study F) |
| 7 | **QUIC anti-amplification** | How many rounds do PQ chains need over QUIC? | ✅ Analytical (8 configs) |
| 8 | **Side channels** | Does ML-KEM decapsulation leak timing? | 🟡 Measured, one experiment unresolved (Study J) |

## Research questions

| ID | Question | Paper § | Status |
|:-:|---|:-:|:-:|
| **RQ1** | What does a hybrid combiner actually guarantee, and what does it leave open? | Part I §3.3 | ✅ Answered |
| **RQ2** | What is the marginal CPU, byte and latency cost of X25519MLKEM768 in a real TLS 1.3 handshake? | Part I §5.4 | ✅ Measured |
| **RQ3** | Which negotiation and wire-size effects decide whether that cost is paid in extra round trips? | Part I §5.5 | ✅ Measured |
| **RQ4** | How should urgency and sequencing be decided, and what architecture keeps the next algorithm change cheap? | Part I §6, §7 | ✅ Analytical |
| **RQ5** | What do resumption and 0-RTT actually save on CPU and bytes? | Part II §5 | ✅ Measured |
| **RQ6** | Does 0-RTT replay remain a real risk with modern anti-replay? | Part II §5.3 | ✅ Measured |
| **RQ7** | How many extra rounds do PQ authentication chains require over QUIC? | Part II §4 | ✅ Analytical |
| **RQ8** | Does ML-KEM-768 decapsulation leak timing? | Part II §8 | 🟡 Partly resolved |

## Scope

**In scope (Part I)**

- Post-quantum transition of key establishment in TLS 1.3.
- Hybrid key exchange (`X25519MLKEM768`, RFC 10024).
- Reproducible measurement of CPU, byte and flight costs.
- Negotiation behavior across six client/server scenarios.
- Crypto-agile architecture and migration sequencing.
- Mosca margin and data-class prioritization.

**In scope (Part II)**

- Resumption (`psk_dhe_ke`) and 0-RTT handshakes.
- 0-RTT replay under anti-replay ON/OFF (stateless and stateful tickets).
- QUIC anti-amplification and packetisation for PQ chains.
- Time to first byte (TTFB) across Terrestrial / LEO / MEO / GEO.
- LoRa (EU868) and NB-IoT constrained networks.
- Capacity planning (cores) from measured CPU.
- MCU masking cost (Cortex-M4F, from cited data).
- Side-channel timing tests (dudect) of ML-KEM-768 decapsulation.

**Out of scope**

- New cryptographic primitives.
- Quantum-safe signature measurement (ML-DSA sizes only, from FIPS 204).
- Network-level latency (model outputs only).
- Production deployment or operational readiness.
- CRQC date forecasting (Z is a swept parameter).
- QKD deployment claims (formula only, not measured).

**Explicit non-goals**

- Proving that hybrid key exchange is an end state (NIST: "typically temporary").
- Proving that any specific primitive is superior.
- Producing a reference implementation before Protocol v0.2 is frozen.
- Reproducing the 15–28% latency-penalty claim from the supplied draft. It was refuted (Part I, Appendix C).

## Five research axes

| Axis | Focus | Status |
|:-:|---|:-:|
| **A1 — Assessment** | Cryptographic inventory, vulnerability, hybrid-security bound | ✅ Paper I §3, §4 |
| **A2 — Monitoring & measurement** | Reproducible TLS 1.3 benchmarks, negotiation behavior | ✅ Paper I §5 |
| **A3 — Protection & architecture** | Crypto-agile architecture, transition planning | ✅ Paper I §6 |
| **A4 — Coupling & case studies** | Mosca margin, capacity planning, data-class ranking | ✅ Paper I §7 |
| **A5 — Experimental evaluation** | Methodology, discrepancy register, side-channel tests | ✅ Paper I §10, Paper II §8 |

## What is measured vs. what is claimed

**Measured in Part I**

- **30,000 full TLS 1.3 handshakes per group** (X25519, ML-KEM-768, X25519MLKEM768) with OpenSSL 3.0.13 + oqs-provider.
- **Primitive costs** for ML-KEM-512/768/1024 (liboqs `speed_kem`).
- **Negotiation behavior** across six scenarios (3,000 handshakes each), including the **HelloRetryRequest** penalty.
- **Flight sizes** for the hybrid handshake with an ECDSA P-256 leaf.
- **Bootstrap confidence intervals** (4,000 resamples, seed `20261203`).

**Measured in Part II**

- **27,000 handshakes** across 3 modes (full / resume / 0-RTT) × 2 groups × 3 runs × 3,000.
- **0-RTT replay** under anti-replay ON (default), OFF (`SSL_OP_NO_ANTI_REPLAY`), and stateful tickets.
- **Side-channel timing** (dudect) on ML-KEM-768 decapsulation: 200,000 measurements per experiment, 3 experiments, 2 runs.
- **Flight sizes** for all modes (full / resume / 0-RTT).

**Analytical (computed, not measured)**

- Wire-size and TCP-flight model for ML-DSA certificate chains (FIPS 204 sizes).
- QUIC anti-amplification and packetisation model.
- TTFB across four network classes (Terrestrial / LEO / MEO / GEO), with assumed RTTs.
- LoRa (EU868) airtime and NB-IoT transport-block analysis.
- Capacity planning from measured CPU deltas.
- Mosca margins for five synthetic data classes.
- MCU masking cost (from cited [C] data, not measured here).

**Not claimed**

- Network-level latency (model outputs only, no real network).
- ML-DSA authentication by measurement (sizes only).
- Hybrid as an end state (NIST: "typically temporary").
- A CRQC date forecast (Z is a swept parameter).
- Production deployment or operational readiness.

## Evidentiary labels

Every table, figure and headline number in the papers carries one of four labels.

| Label | Meaning |
|:-:|---|
| **[M]** | **Measured**: produced by running code for this paper. |
| **[A]** | **Analytical**: computed from published sizes or [M] values with a stated model. |
| **[I]** | **Illustrative**: built on stated assumptions, not real data. |
| **[C]** | **Cited**: taken from a source in the reference list. |

Combined labels (for example `[M → A]` or `[A, I]`) mean a figure mixes inputs of both kinds. The convention is enforced throughout both manuscripts and appendices.

## Key findings, Part I

1. **Corrected hybrid bound** (paper Eq. 4): `Adv_Hyb ≤ min{Adv_cl, Adv_pq} + Adv_KDF`. The sum bound in the supplied draft is vacuous when one component fails, which is exactly the case the argument is about.
2. **Hybrid cost measured:** +72 µs median total CPU per handshake vs. X25519 (+12%), 95% bootstrap interval 71–74 µs.
3. **Wire overhead:** +1,176 B (client) and +1,087 B (server) per flight.
4. **No extra round trip** with an ECDSA leaf under an initial window of ten segments.
5. **HelloRetryRequest penalty:** one extra round trip (5 flights instead of 3) when the client offers hybrid and the server supports only X25519.
6. **ML-DSA-65 two-cert chain:** computed 15.7 kB server flight, above the 14.5 kB initial window.
7. **15–28% latency-penalty claim not reproduced** (it was in the supplied draft).
8. **Mosca margin ranking robust** for classes 4–5 (exposed for all Z in the sweep) and 1–2 (never exposed); class 3 is Z-sensitive.

## Key findings, Part II

9. **Resumption removes certificate work, not key-exchange work:** hybrid resumed (547 µs) is cheaper than full X25519 (650 µs) **[M, Study E]**.
10. **0-RTT saves less than resumption on CPU:** 586 µs (−31% vs. full hybrid), because early-data keys and extra processing are added **[M, Study E]**.
11. **The hybrid delta is 160–195 µs in every mode** (full / resume / 0-RTT), larger than Part I's +72 µs because of session drift **[M, Study E]**.
12. **0-RTT replay:** 0/10 accepted with anti-replay ON; **10/10 accepted with anti-replay OFF** (the OpenSSL default for this configuration) **[M, Study F]**.
13. **QUIC anti-amplification bites before IW10:** every ML-DSA chain exceeds the 7,200 B budget and needs at least 2 rounds **[A, QUIC model]**.
14. **ML-DSA-65 two-cert chain over QUIC:** 2 rounds (vs. 1 over TCP), +1 RTT penalty **[A, QUIC model]**.
15. **dudect experiment 0 (valid ciphertext): no leak detected** (all |t| ≤ 2.93) **[M, Study J]**.
16. **dudect experiment 1 (invalid ciphertext): unresolved** (−10.45 / −4.69 at the median crop; needs a bare-metal rerun) **[M, Study J]**.
17. **Positive control (experiment 2): |t| > 10,000.** The instrument detects gross leaks **[M, Study J]**.
18. **LoRa EU868, DR0, 16 kB server flight:** 862 s airtime at a 1% duty cycle **[A, constrained model]**.

> [!NOTE]
> Findings 9–11 quote pooled medians from Study E. The bar values in `g_resume.png` are the **mean of the three per-run medians**, so they differ slightly (for example 541 µs hybrid resumed and 663 µs full X25519).

## Methodological choices

The TLS group, primitive sizes and measurement protocol are fixed in advance and recorded in `docs/decisions/`.

**TLS group**

| Group | Outcome | Reason |
|---|:-:|---|
| X25519 | ✅ Baseline | Classical, deployed, RFC 8446 |
| ML-KEM-768 | ✅ PQ-only baseline | FIPS 203, standardized |
| **X25519MLKEM768** | ✅ **Selected (hybrid)** | RFC 10024, deployed in Chrome and Firefox |

**Measurement environment** (Part I paper, Table 3)

| Parameter | Value |
|---|---|
| Machine | Cloud KVM virtual machine, 2 vCPU, Intel Xeon @ 2.10 GHz, 8 GB RAM; shared host, no CPU pinning |
| OS / kernel | Ubuntu 24.04, kernel 6.18.44 |
| OpenSSL | 3.0.13 (system build) |
| oqs-provider | commit `bad5f86` |
| liboqs | 0.18.0-dev, commit `43f2367` |
| Compiler | gcc 13.3, `-O2` |
| Transport | In-memory (memory BIOs), no network or kernel cost |
| Authentication | Self-signed ECDSA P-256 leaf (386 B DER) |
| Seed | Fixed (`20261203`) |
| Handshakes per group (Part I) | 30,000 |
| Handshakes per mode (Part II) | 3,000 × 3 runs |

**Statistical protocol**

| Step | Method |
|---|---|
| Central tendency | Median (not mean; heavy tail) |
| Confidence interval | Bootstrap, 4,000 resamples, seed `20261203` |
| Effect size | Common-Language Effect Size (CLES) |
| Distribution comparison | Mann–Whitney U |
| Side-channel test | dudect (fixed-vs-random, Welch t, \|t\| > 4.5) |

## Experimental programme

### Part I: TLS 1.3 (v0.1.0)

| Component | Count | Detail |
|---|:-:|---|
| Studies | 4 | A (primitives), B (handshake CPU), C (negotiation), D (analytical) |
| TLS groups | 3 | X25519, ML-KEM-768, X25519MLKEM768 |
| Scenarios | 6 | C1–C6, including HRR-triggering combinations |
| Handshakes (Study B) | 90,000 | 30,000 × 3 groups |
| Handshakes (Study C) | 18,000 | 3,000 × 6 scenarios |
| Validation tests | 53 | All passing |

### Part II: QUIC, 0-RTT, side channels (v0.2.0)

| Study | Focus | Sample | Status |
|:-:|---|---|:-:|
| **E** | Resumption + 0-RTT (full / resume / 0-RTT) | 27,000 handshakes (3 modes × 3 runs × 3,000, per the two groups) | ✅ Executed |
| **F** | 0-RTT replay (anti-replay ON / OFF) | 3 configurations × 10 replays per group | ✅ Executed |
| **J** | Side channel (dudect, ML-KEM-768 decapsulation) | 200,000 measurements × 3 experiments × 2 runs | ✅ Executed (exp. 1 unresolved) |
| **QUIC** | Anti-amplification + flight model | Analytical (8 configurations) | ✅ Executed |
| **TTFB** | Terrestrial / LEO / MEO / GEO | Analytical | ✅ Executed |
| **LoRa / NB-IoT** | Constrained networks | Analytical | ✅ Executed |
| **Validation tests** | Part II | 55 | ✅ All passing |

| Stage | Status |
|---|:-:|
| Study A (primitives) | ✅ Completed |
| Study B (handshake CPU) | ✅ Completed |
| Study C (negotiation) | ✅ Completed |
| Study D (analytical) | ✅ Completed |
| Study E (resumption / 0-RTT) | ✅ Completed |
| Study F (replay) | ✅ Completed |
| Study J (side channel) | 🟡 Completed, experiment 1 unresolved |
| Reproducibility diff (Part I) | ✅ `0.00` (all 9 medians) |

**Reproducibility snapshot (Part I)**

| Check | Result |
|---|---|
| Median CPU diff (3 groups × 3 metrics) | `0.00` |
| Bootstrap CI (total CPU) | `[71.08, 73.83] µs` (paper: `[71, 74]`) |
| CLES | `0.711` (paper: `0.71`) |
| Test suite | `53 / 53 passed` |

---

## Figures

Figures are stored in two folders: `figures/conceptual/` (Figures 1–13) and `figures/Part_II/` (eight `g_*.png` files). Select any image to open the full-size file.

> [!WARNING]
> **Read the labels.** Figures 1–9 are illustrative **[I]** conceptual diagrams, not executed results (threat [T3](#threats-to-validity)). Figure 3 shows the **superseded sum form** of the hybrid bound; the corrected bound is `min{Adv_cl, Adv_pq} + Adv_KDF` (paper Eq. 4). The numbers drawn in Figures 5, 6 and 7 are **not** the executed measurements. The measured results are in Part II (`g_resume`, `g_replay`, `g_timing`) and in `measurements/`.

### Part I: conceptual figures [I]

<p align="center">
  <a href="figures/conceptual/Figure_01_QuantGuard_Lattice_LWE_Noise_Geometry.png"><img src="figures/conceptual/Figure_01_QuantGuard_Lattice_LWE_Noise_Geometry.png" alt="Figure 1: Module-LWE lattice illustration" width="720"></a>
  <br><sub><b>Figure 1 [I].</b> Module-LWE intuition on a lattice: <code>b = A·s + e (mod q)</code> is the point <code>A·s mod q</code> displaced by a small noise vector <code>e</code>. Distinguishing <code>b</code> from uniform is believed to be intractable.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_02_QuantGuard_Hybrid_Key_Exchange_Flow.png"><img src="figures/conceptual/Figure_02_QuantGuard_Hybrid_Key_Exchange_Flow.png" alt="Figure 2: Two-dimensional projection of an n-dimensional integer lattice" width="720"></a>
  <br><sub><b>Figure 2 [I].</b> Alternative rendering of the lattice illustration: a 2D projection of an <i>n</i>-dimensional integer lattice with the same <code>b = A·s + e (mod q)</code> construction.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_03_QuantGuard_Hybrid_Security_Venn_Diagram.png"><img src="figures/conceptual/Figure_03_QuantGuard_Hybrid_Security_Venn_Diagram.png" alt="Figure 3: Hybrid security Venn diagram" width="720"></a>
  <br><sub><b>Figure 3 [I].</b> Hybrid security: secure if at least one primitive holds. Classical X25519 is broken by Shor's algorithm (future CRQC); ML-KEM-768 only by a hypothetical algebraic breakthrough. <b>Note:</b> the formula printed in the figure is the superseded sum bound; the corrected bound is a minimum (paper Eq. 4).</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_04_QuantGuard_Key_Size_Payload_Comparison.png"><img src="figures/conceptual/Figure_04_QuantGuard_Key_Size_Payload_Comparison.png" alt="Figure 4: Public key and ciphertext size comparison" width="720"></a>
  <br><sub><b>Figure 4 [I].</b> Public key and ciphertext sizes at NIST Security Level 3: X25519 (32 / 32 B), ML-KEM-768 (1,184 / 1,088 B), X25519MLKEM768 (1,216 / 1,120 B).</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_05_QuantGuard_CPU_Overhead_Iterations.png"><img src="figures/conceptual/Figure_05_QuantGuard_CPU_Overhead_Iterations.png" alt="Figure 5: CPU processing overhead across handshake iterations" width="720"></a>
  <br><sub><b>Figure 5 [I].</b> Illustrative plan for CPU time per handshake across iterations for X25519, ML-KEM-768 and hybrid. The plotted values are not the executed measurements (Study B: 30,000 handshakes per group, median total CPU 598 / 477 / 670 µs).</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_06_QuantGuard_Handshake_Latency_vs_RTT.png"><img src="figures/conceptual/Figure_06_QuantGuard_Handshake_Latency_vs_RTT.png" alt="Figure 6: Handshake latency versus RTT" width="720"></a>
  <br><sub><b>Figure 6 [I].</b> Illustrative handshake latency across LAN, WAN and mobile/satellite settings for classical, pure PQC and hybrid. Network-level latency is <b>not</b> measured or claimed by this project (model outputs only).</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_07_QuantGuard_Throughput_by_Packet_Size.png"><img src="figures/conceptual/Figure_07_QuantGuard_Throughput_by_Packet_Size.png" alt="Figure 7: Throughput versus effective payload size" width="720"></a>
  <br><sub><b>Figure 7 [I].</b> Illustrative post-handshake throughput versus effective payload size for classical and hybrid, with the fragmentation zone and the ≈2.3 KB handshake expansion marked.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_08_QuantGuard_Crypto_Agility_Architecture.png"><img src="figures/conceptual/Figure_08_QuantGuard_Crypto_Agility_Architecture.png" alt="Figure 8: Crypto-agile abstraction layer architecture" width="720"></a>
  <br><sub><b>Figure 8 [I].</b> Crypto-agile abstraction layer: applications; transport and application interfaces (TLS, IPsec, SSH, QUIC); an agility layer (policy and negotiation engine, provider abstraction interface, telemetry and CBOM inventory); and cryptographic providers (OpenSSL providers, PKCS#11, liboqs).</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_09_QuantGuard_PQC_Migration_Roadmap.png"><img src="figures/conceptual/Figure_09_QuantGuard_PQC_Migration_Roadmap.png" alt="Figure 9: Phased enterprise transition roadmap to post-quantum cryptography" width="720"></a>
  <br><sub><b>Figure 9 [I].</b> Phased enterprise transition roadmap: discovery and inventory, hybrid TLS/VPN deployment, PKI and authentication upgrade, and deprecation of classical primitives, against NIST IR 8547 milestones.</sub>
</p>

### Part II: conceptual figures

<p align="center">
  <a href="figures/conceptual/Figure_10_QuantGuard_TLS13_vs_QUIC_Wire_Size.png"><img src="figures/conceptual/Figure_10_QuantGuard_TLS13_vs_QUIC_Wire_Size.png" alt="Figure 10: TLS 1.3 versus QUIC hybrid handshake wire size" width="720"></a>
  <br><sub><b>Figure 10 [M → A].</b> Hybrid handshake wire size over TLS 1.3 (TCP) and QUIC (UDP). TLS sizes come from Study B (ClientHello 1,379 B, ServerHello+Certificate flight 1,845 B; the 80 B client Finished flight is not drawn). The QUIC split is analytical: the client share spans two Initial packets (1,200 B + 179 B) against the 7,200 B anti-amplification budget.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_11_QuantGuard_Constrained_Networks_Matrix.png"><img src="figures/conceptual/Figure_11_QuantGuard_Constrained_Networks_Matrix.png" alt="Figure 11: Constrained networks matrix" width="720"></a>
  <br><sub><b>Figure 11 [I].</b> Constrained-networks matrix: feasibility of a full hybrid handshake across LoRaWAN, NB-IoT, LTE-M, satellite and MCU-class links. See <code>g_constr.png</code> below for the analytical version.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_12_QuantGuard_Latency_0RTT_Impact.png"><img src="figures/conceptual/Figure_12_QuantGuard_Latency_0RTT_Impact.png" alt="Figure 12: Latency and 0-RTT impact" width="720"></a>
  <br><sub><b>Figure 12 [I].</b> Conceptual view of the latency impact of 0-RTT on the hybrid handshake. Measured CPU and bytes are in <code>g_resume.png</code>; replay behavior is in <code>g_replay.png</code>.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_13_QuantGuard_SideChannel_Risk_Profile.png"><img src="figures/conceptual/Figure_13_QuantGuard_SideChannel_Risk_Profile.png" alt="Figure 13: Side-channel risk profile" width="720"></a>
  <br><sub><b>Figure 13 [I].</b> Conceptual side-channel risk profile for ML-KEM deployments. It is a judgement built on the literature, not a measured risk score. The measured timing test is in <code>g_timing.png</code>.</sub>
</p>

### Part II: measured and analytical figures

<p align="center">
  <a href="figures/Part_II/g_resume.png"><img src="figures/Part_II/g_resume.png" alt="Resumption and 0-RTT: measured CPU and bytes" width="720"></a>
  <br><sub><b>g_resume [M].</b> Study E: CPU per handshake (client segment below, server above) and bytes on the wire for full, resumed (<code>psk_dhe_ke</code>) and 0-RTT handshakes, X25519 vs. X25519MLKEM768. Bars show the mean of three run medians (3 runs × 3,000 handshakes per group and mode). The full handshake includes one NewSessionTicket.</sub>
</p>

<p align="center">
  <a href="figures/Part_II/g_replay.png"><img src="figures/Part_II/g_replay.png" alt="0-RTT replay: harness and observations" width="720"></a>
  <br><sub><b>g_replay [M].</b> Study F: a byte-identical replay of a 1,553 B hybrid ClientHello with early data. Accepted: 0/10 with stateless tickets and anti-replay ON (default); 0/10 with stateful tickets; <b>10/10 with <code>SSL_OP_NO_ANTI_REPLAY</code></b>. Same result for X25519 and X25519MLKEM768. Anti-replay state is per process in OpenSSL 3.0.13; a multi-server fleet is not covered.</sub>
</p>

<p align="center">
  <a href="figures/Part_II/g_timing.png"><img src="figures/Part_II/g_timing.png" alt="Decapsulation timing test (dudect-style)" width="720"></a>
  <br><sub><b>g_timing [M].</b> Study J: dudect-style Welch t for ML-KEM-768 decapsulation (liboqs, x86-64), 200,000 measurements per experiment. Five bars per run (uncropped, ≤p50, ≤p75, ≤p90, ≤p99); run 1 navy, run 2 ochre. Valid ciphertexts stay inside |t| = 4.5; the invalid-ciphertext experiment is <b>unresolved</b> and needs a bare-metal rerun. The positive control (leaky compare) exceeds |t| > 10,000 after cropping.</sub>
</p>

<p align="center">
  <a href="figures/Part_II/g_quic.png"><img src="figures/Part_II/g_quic.png" alt="QUIC packetisation and the server byte budget" width="720"></a>
  <br><sub><b>g_quic [A].</b> QUIC packetisation and the server byte budget. An X25519-only client (198 B ClientHello) gives a 3 × 1,200 = 3,600 B budget; the hybrid ClientHello (1,374 B) spans two Initial packets, giving 3 × 2,400 = 7,200 B. Server flights: ECDSA-P256 1.8 / 2.2 kB; ML-DSA-44 8.0 / 12.2 kB; ML-DSA-65 10.6 / 16.3 kB; ML-DSA-87 14.0 / 21.7 kB (1 / 2 certificates).</sub>
</p>

<p align="center">
  <a href="figures/Part_II/g_ttfb.png"><img src="figures/Part_II/g_ttfb.png" alt="Time to first response byte by transport and resumption" width="720"></a>
  <br><sub><b>g_ttfb [A, I].</b> Modelled time to first response byte for TCP+TLS and QUIC, full and 0-RTT, with an ECDSA chain (left) and a two-certificate ML-DSA-65 chain (right). RTTs are <b>assumed</b> (50 / 40 / 150 / 600 ms for Terrestrial / LEO / MEO / GEO); CPU and loss are omitted.</sub>
</p>

<p align="center">
  <a href="figures/Part_II/g_cap.png"><img src="figures/Part_II/g_cap.png" alt="Server CPU needed at 100,000 handshakes per second" width="720"></a>
  <br><sub><b>g_cap [M → A].</b> Server cores needed at 100,000 new handshakes per second: full 22.2 (X25519) vs. 30.2 (hybrid), resumed 18.8 vs. 26.8, 0-RTT 20.4 vs. 28.7. Handshake traffic: 0.9 Gbit/s (X25519 full) vs. 2.7 (hybrid full) and 2.5 (hybrid 0-RTT). Cores = rate × median server CPU of Study E (ECDSA test certificate, in-memory, no I/O or kernel cost).</sub>
</p>

<p align="center">
  <a href="figures/Part_II/g_constr.png"><img src="figures/Part_II/g_constr.png" alt="Feasibility of a full hybrid handshake on constrained links" width="720"></a>
  <br><sub><b>g_constr [A; inputs C].</b> Feasibility of a full hybrid handshake on constrained links. LoRaWAN EU868: infeasible (hours of airtime under duty-cycle limits, not a protocol error). NB-IoT: conditional. Cortex-M4 / ESP32: conditional on buffer size and CPU. LTE-M and satellite: feasible, RTT-bound. Sources: TTN EU868 payload table [C], NB-IoT block sizes (Wang et al.) [C], Semtech airtime formula [A].</sub>
</p>

<p align="center">
  <a href="figures/Part_II/g_side.png"><img src="figures/Part_II/g_side.png" alt="Side-channel axes versus deployment environment" width="720"></a>
  <br><sub><b>g_side [C, I].</b> Side-channel axes (timing, power/EM, fault injection, cache/µ-architecture) against deployment environments, with the primary mitigation for each. Relative exposure is an illustrative judgement built on the literature; it is <b>not</b> a measured risk score.</sub>
</p>

---

## Installation

Requires Python 3.10+, NumPy 1.26+ and SciPy 1.12+.

```bash
pip install pqguard
```

From source (development):

```bash
git clone https://github.com/gitdeeper16/QuantGuard.git
cd QuantGuard
pip install -e ".[dev]"
```

> [!NOTE]
> The PyPI package is named **`pqguard`**, while the import name is **`quantguard`**. This mirrors Pillow → `import PIL` and scikit-learn → `import sklearn`.

## Quickstart

```python
from quantguard import (
    mosca_margin,
    capacity_planning,
    wire_size_analysis,
)

# 1. Mosca margin, M = X + Y - Z (paper §4.2); M > 0 means exposed.
#    X = years the data must stay confidential
#    Y = years needed to migrate
#    Z = years until a CRQC (a swept parameter, not a forecast)
#    Example: class 3 of the paper's synthetic Table 2 at Z = 10 gives +6.0.
margin = mosca_margin(X=12.0, Y=4.0, Z=10.0)
print(f"Mosca margin = {margin:+.1f} years  (exposed = {margin > 0})")

# 2. Capacity planning from a measured CPU delta
#    Part I measured +72 µs; Part II measured 160–195 µs in session-drifted runs.
plan = capacity_planning(delta_cpu_us=72, target_qps=10_000)
print(f"Additional cores required: {plan['extra_cores']:.2f}")

# 3. Wire-size model for a hybrid handshake
sizes = wire_size_analysis(group="X25519MLKEM768", signature="ECDSA-P256")
print(f"Client flight: {sizes['client_bytes']} B")
print(f"Server flight: {sizes['server_bytes']} B")
```

## Command-line interface

```bash
pqguard --version
# pqguard 0.2.0

pqguard --info
# QuantGuard v0.2.0 — measurement-driven research on PQC transition.
# Part I DOI:  10.5281/zenodo.24766430
# Part II DOI: 10.5281/zenodo.24807085
# OSF:         10.17605/OSF.IO/W4S7Y
# Figshare:    10.6084/m9.figshare.35203780
# Repo:        https://github.com/gitdeeper16/QuantGuard
```

Subcommands:

```bash
pqguard-analyze    # Analyze Study B handshake CPU data
pqguard-model      # Model Study D wire sizes and flights
pqguard-mosca      # Compute Mosca margins
pqguard-capacity   # Capacity-planning calculation
pqguard-wire       # Wire-size analysis for a given TLS group
```

## Features

| Feature | Status |
|---|:-:|
| Corrected hybrid-security bound (`min{Adv_cl, Adv_pq} + Adv_KDF`) | ✅ |
| Measured TLS 1.3 handshake CPU (30k × 3 groups) | ✅ |
| Negotiation behavior (6 scenarios, HRR detection) | ✅ |
| Wire-size model (ML-DSA sizes from FIPS 204) | ✅ |
| Mosca margin calculator | ✅ |
| Capacity-planning calculator | ✅ |
| Bootstrap confidence intervals (4,000 resamples) | ✅ |
| CLES effect size | ✅ |
| Resumption + 0-RTT CPU and bytes (Study E) | ✅ |
| 0-RTT replay, anti-replay ON / OFF (Study F) | ✅ |
| Side-channel dudect test (Study J) | 🟡 One experiment unresolved |
| QUIC anti-amplification model | ✅ |
| TTFB by network class (LEO / MEO / GEO) | ✅ |
| LoRa / NB-IoT constrained networks | ✅ |
| MCU masking cost (Cortex-M4F, cited data) | ✅ |
| CLI (`pqguard --version`, `--info`, subcommands) | ✅ |
| Reproducibility diff = 0.00 (Part I) | ✅ |
| 108 validation tests passing | ✅ |

## Repository structure

```text
QuantGuard/
├── README.md
├── PROJECT_STATUS.md
├── CHANGELOG.md
├── CITATION.cff
├── LICENSE                     # CC-BY-4.0 docs, MIT code
├── AUTHORS.md
├── INVENTORY.md
│
├── docs/
│   ├── manuscript/
│   │   ├── QuantGuard_Research_Paper_v0.1.0.pdf   # Part I
│   │   ├── QuantGuard_Research_Paper_v0.2.0.pdf   # Part II
│   │   ├── appendices/                            # 6 appendices (A–F)
│   │   └── figures/                               # 6 paper figures
│   ├── protocol/               # Protocol v0.1 template
│   └── decisions/              # Q1–Q5 decision log
│
├── figures/
│   ├── conceptual/             # Figure_01 … Figure_13 (PNG)
│   └── Part_II/                # g_*.png, 8 figures (PNG)
│
├── measurements/               # Reproducible benchmarks
│   ├── Study_A_Primitives/     # liboqs speed_kem
│   ├── Study_B_Handshake_CPU/  # 30,000 handshakes × 3 groups
│   ├── Study_C_Negotiation/    # 3,000 handshakes × 6 scenarios
│   ├── Study_D_Analytical/     # Wire-size + TCP-flight model
│   ├── Study_E_Resumption_0RTT/     # Part II: full / resume / 0-RTT
│   ├── Study_F_Replay/              # Part II: anti-replay ON / OFF
│   ├── Study_J_SideChannel/         # Part II: dudect
│   └── Part_II_Models/              # Part II: QUIC, TTFB, LoRa, NB-IoT, capacity, MCU, orbit
│
├── harness/                    # Measurement tools (Part I)
│   ├── tls13_handshake_bench.c
│   ├── tls13_handshake_bench_v2.c
│   ├── Makefile
│   ├── scripts/
│   └── configs/
│
├── src/quantguard/             # Python package (import name)
│   ├── __init__.py
│   ├── analyze_study_b.py
│   ├── model_study_d.py
│   ├── mosca_margin.py
│   ├── capacity_planning.py
│   ├── wire_size_analysis.py
│   └── py.typed
│
├── analysis/                   # Analysis scripts (legacy layout) + plots/
├── tests/                      # 108 validation tests
│   ├── study_a/                # 10 tests
│   ├── study_b/                # 11 tests
│   ├── study_c/                # 13 tests
│   ├── study_d/                # 17 tests
│   └── part_ii/                # 55 tests
│       ├── study_e/            # 19 tests
│       ├── study_f/            # 6 tests
│       ├── study_j/            # 8 tests
│       └── test_models.py      # 22 tests
├── design/                     # Architecture and threat model
├── data/                       # External data
├── results/                    # Processed results
├── logs/                       # Execution traces
└── netlify/                    # Site content (v0.1.0)
```

This is a **protocol plus executed measurements** repository. It is not a general-purpose PQC library.

## Testing and verification

| Element | Status |
|---|:-:|
| Problem formulation | ✅ Complete |
| Hybrid-security bound | ✅ Corrected (paper Eq. 4) |
| Measurement protocol | ✅ Frozen (seeds, versions, commits) |
| Study A (primitives) | ✅ Executed |
| Study B (handshake CPU) | ✅ Executed (90,000 handshakes) |
| Study C (negotiation) | ✅ Executed (18,000 handshakes) |
| Study D (analytical) | ✅ Executed |
| Study E (resumption / 0-RTT) | ✅ Executed (27,000 handshakes) |
| Study F (replay) | ✅ Executed (3 configurations × 10 replays per group) |
| Study J (side channel) | 🟡 Executed (200,000 measurements per experiment); experiment 1 unresolved |
| Automated tests | ✅ 108 / 108 passed (53 Part I + 55 Part II) |
| Reproducibility diff | ✅ 0.00 (all 9 medians, Part I) |
| Final decision | 🟡 Under review |

```bash
pytest tests/ -q
# 108 passed
```

## What this repository does not claim

- ✖ That hybrid key exchange is an end state.
- ✖ That any specific PQC primitive is superior.
- ✖ Network-level latency (model outputs only).
- ✖ ML-DSA authentication measured (sizes only, from FIPS 204).
- ✖ CRQC date forecasts (Z is a swept parameter).
- ✖ Production deployment or operational readiness.
- ✖ A general-purpose PQC library.
- ✖ That ML-KEM decapsulation is free of timing leaks (Part II §8: experiment 1 unresolved; needs a bare-metal rerun).

## Threats to validity

| # | Threat | Description |
|:-:|---|---|
| T1 | Measurement environment | Single shared cloud VM (2 vCPU, no CPU pinning); no replication on other hardware. |
| T2 | Version pinning | OpenSSL 3.0.13, oqs-provider `bad5f86`, liboqs 0.18.0-dev `43f2367`; other versions may differ. |
| T3 | Illustrative figures | The figures in `figures/conceptual/` are plans of analysis or conceptual diagrams ([I]), except where a caption states otherwise (Figure 10); real data is in `measurements/` and `figures/Part_II/`. |
| T4 | Analytical wire-size model | ML-DSA sizes from FIPS 204; no measured ML-DSA handshakes yet. |
| T5 | Bootstrap seed | 4,000 resamples with seed `20261203`; different seeds may shift CIs marginally. |
| T6 | Author-on-author reasoning | The hypothesis and the protocol were written by the same author. |
| T7 | Session drift (Part II) | The Part II hybrid delta (160–195 µs) is larger than Part I (+72 µs) because of session drift; this is not a contradiction. |
| T8 | Side-channel experiment 1 unresolved | dudect experiment 1 (invalid ciphertext) shows −10.45 / −4.69 at the median crop; possible timer quantization on a VM. |

## Related work

| Area | References | Role |
|---|---|---|
| Post-quantum cryptography | Shor (1994); NIST FIPS 203/204/205 | Primitive background |
| TLS 1.3 | RFC 8446; RFC 10024 | Protocol and hybrid group |
| QUIC | RFC 9000; RFC 9001; RFC 9002 | Part II protocol |
| Hybrid key exchange | Bindel et al.; Stebila et al.; Celi et al. | Combiners and proofs |
| Harvest-now-decrypt-later | Mosca (2018); NIST IR 8547 | Threat framing |
| Crypto-agility | Housley; NIST SP 800-227 (draft) | Architecture |
| Measurement methodology | Georges et al.; Laaber et al.; Raasveldt et al. | Benchmark design |
| Mosca margin | Mosca (2018); Mosca & Piani (2024) | Migration timing |
| 0-RTT / replay | Aviram et al.; Fischlin & Günther; RFC 8470 | Part II |
| Side channels | dudect; KyberSlash; Bos et al. (2021); Pessl & Prokop | Part II |
| Constrained networks | LoRaWAN EU868; NB-IoT (3GPP); pqm4 | Part II |
| QKD | Scarani et al.; Diamanti et al. | Out-of-scope formula only |

## Citation

Machine-readable metadata is in [`CITATION.cff`](CITATION.cff).

**Part I (APA)**

> Baladi, S. (2026). *QuantGuard: A Measurement-Driven Research Framework for Post-Quantum Cryptographic Transition* (Version 0.1.0). Zenodo. https://doi.org/10.5281/zenodo.24766430

**Part II (APA)**

> Baladi, S. (2026). *Post-Quantum Transition in TLS 1.3 and QUIC: A Measurement-Driven Performance Analysis* (QuantGuard Part II, Version 0.1.0). Zenodo. https://doi.org/10.5281/zenodo.24807085

<details>
<summary><b>BibTeX (protocol, Part I)</b></summary>

```bibtex
@misc{baladi2026quantguard,
  author    = {Baladi, Samir},
  title     = {QuantGuard: A Measurement-Driven Research Framework for Post-Quantum Cryptographic Transition},
  year      = {2026},
  version   = {0.1.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24766430},
  url       = {https://doi.org/10.5281/zenodo.24766430},
  note      = {OSF Preregistration: 10.17605/OSF.IO/W4S7Y. Figshare: 10.6084/m9.figshare.35203780}
}
```

</details>

<details>
<summary><b>BibTeX (Part II)</b></summary>

```bibtex
@misc{baladi2026quantguard_partii,
  author    = {Baladi, Samir},
  title     = {Post-Quantum Transition in TLS 1.3 and QUIC: A Measurement-Driven Performance Analysis},
  year      = {2026},
  version   = {0.1.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24807085},
  url       = {https://doi.org/10.5281/zenodo.24807085},
  note      = {QuantGuard Part II. Part I: 10.5281/zenodo.24766430}
}
```

</details>

<details>
<summary><b>BibTeX (Python package)</b></summary>

```bibtex
@misc{baladi2026quantguard_pypi,
  author       = {Baladi, Samir},
  title        = {{pqguard}: Python Package for the QuantGuard Protocol},
  year         = {2026},
  month        = {December},
  howpublished = {Python Package Index (PyPI)},
  url          = {https://pypi.org/project/pqguard/},
  note         = {Install: pip install pqguard. Import name: quantguard. MIT License.}
}
```

</details>

**Related identifiers**

| Resource | Identifier | Type |
|---|---|:-:|
| OSF preregistration | [10.17605/OSF.IO/W4S7Y](https://doi.org/10.17605/OSF.IO/W4S7Y) | DOI |
| Zenodo Part I | [10.5281/zenodo.24766430](https://doi.org/10.5281/zenodo.24766430) | DOI |
| Zenodo Part II | [10.5281/zenodo.24807085](https://doi.org/10.5281/zenodo.24807085) | DOI |
| Figshare (alternative DOI) | [10.6084/m9.figshare.35203780](https://doi.org/10.6084/m9.figshare.35203780) | DOI |
| PyPI | [pqguard](https://pypi.org/project/pqguard/) | Package |
| ORCID | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) | ORCID |

## Author

**Samir Baladi**, Interdisciplinary AI Researcher, Ronin Institute / Rite of Renaissance

| | |
|---|---|
| Email | gitdeeper@gmail.com |
| ORCID | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) |
| Website (primary) | [gitdeeper16.github.io/QuantGuard](https://gitdeeper16.github.io/QuantGuard/) |
| Website (backup) | [quantguard.netlify.app](https://quantguard.netlify.app/) |
| Mirrors | [GitHub](https://github.com/gitdeeper16/QuantGuard) · [GitLab](https://gitlab.com/gitdeeper16/QuantGuard) · [Codeberg](https://codeberg.org/gitdeeper16/QuantGuard) · [Bitbucket](https://bitbucket.org/gitdeeper16/QuantGuard) |

## License

Documentation and papers: **CC BY 4.0**. Code: **MIT** (see [LICENSE](LICENSE)).

---

<div align="center">

**QuantGuard v0.2.0**: *measurement-driven research on post-quantum cryptographic transition.*

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

Part I DOI: 10.5281/zenodo.24766430 · Part II DOI: 10.5281/zenodo.24807085 · ORCID: 0009-0003-8903-0029

</div>
