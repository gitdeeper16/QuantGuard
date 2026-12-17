# Appendix A — Reproducibility and Raw Statistics

> **Source:** Paper v0.1.0, Appendix A
> **Evidentiary label:** [M] — all measurements reported here were produced by running code for this paper.

---

## A.1 Measurement environment

| Item | Value |
|---|---|
| Machine | Cloud virtual machine (KVM), 2 vCPUs, Intel Xeon @ 2.10 GHz, 8 GB RAM, Ubuntu 24.04.5, kernel 6.18.44. Shared host; no CPU pinning or frequency control. |
| TLS stack | OpenSSL 3.0.13 (system build) with oqs-provider (commit bad5f86) over liboqs 0.18.0-dev (commit 43f2367), release build with runtime CPU-feature dispatch; the VM exposes AVX2. |
| Harness | A C program (gcc 13.3, `-O2`) that creates a TLS 1.3 client and a server in one process, joins them with memory BIOs, and drives `SSL_do_handshake` alternately; the thread-CPU clock is read around every call. Network, sockets and kernel are excluded. |
| Authentication | Server certificate: self-signed ECDSA P-256, 386 B DER. Client does not verify the chain (verification disabled) but still verifies CertificateVerify. Session tickets and resumption disabled. |
| Groups | X25519 (classical), mlkem768 (pure ML-KEM-768), X25519MLKEM768 (hybrid). Each side configured with a single group unless stated (Study C). |
| Sample | **Study B:** 3 rounds of 10,000 handshakes per group (30,000 per group), group order rotated between rounds, 200 warm-up handshakes discarded in each run. **Study C:** 3,000 handshakes per scenario. **Study A:** two 3-second runs of `liboqs speed_kem`. |

**Table A.1.** Measurement environment. [M]

---

## A.2 Statistical methods

Distributions are right-skewed by scheduling noise, so **medians** and the **5th and 95th percentiles** are reported rather than means [42].

Differences between groups are differences of medians with **percentile bootstrap intervals**:
- 4,000 resamples
- Seed: `20261203`
- [43]

**Effect size:** Mann-Whitney probability of superiority [44].

**Dependence note:** Handshakes within a run are not independent (the host drifts). Per-round medians are also reported; where the two disagree, the per-round spread is the honest uncertainty.

---

## A.3 Study B — raw statistics

| Group | Client median (µs) | Server median (µs) | Total median (µs) | Total p5–p95 (µs) | Per-round total medians (µs) |
|---|---:|---:|---:|---|---|
| X25519 | 396 | 202 | 598 | 476–984 | 636 / 589 / 590 |
| ML-KEM-768 | 340 | 136 | 477 | 415–768 | 470 / 482 / 481 |
| X25519MLKEM768 | 425 | 246 | 670 | 575–1134 | 666 / 671 / 683 |

**Table A.2.** Handshake CPU time per handshake, microseconds (30,000 handshakes per group). [M] Total = client + server thread CPU. The last column lists the three per-round medians of the total.

**Hybrid against X25519:**
- Median total difference: **+72 µs**
- 95% bootstrap interval: **71–74 µs**
- Server share: 44 µs
- Client share: 29 µs
- Probability random hybrid > random X25519: **0.71**
- Relative: **+12%** of X25519 median
- Per-round medians of the difference: **30 / 82 / 92 µs**

---

## A.4 Study A — primitive cost

liboqs timings for ML-KEM-768 (two runs):

| Operation | Run 1 (µs) | Run 2 (µs) |
|---|---:|---:|
| Key generation | 8.3 | 7.9 |
| Encapsulation | 8.5 | 9.7 |
| Decapsulation | 11.4 | 12.1 |

**X25519 shared-secret derivation:** ~30.8 µs (OpenSSL `speed`, one run).

**Conclusion:** The three ML-KEM operations together cost less than one X25519 scalar multiplication.

**Note on supplied draft:** The supplied draft stated 0.09–0.14 ms for the hybrid operation. That range is of the right order for a hybrid handshake with signatures, but it is not a primitive cost and is not what Study A measures.

---

## A.5 Reproducibility checklist

- [x] Machine specs documented
- [x] TLS stack versions and commits documented
- [x] Harness source described
- [x] Authentication config documented
- [x] Sample sizes documented
- [x] Warm-up discarded (200 per run)
- [x] Group order rotated between rounds
- [x] Statistical method documented (bootstrap, seed, resamples)
- [x] Effect size reported (Mann-Whitney)
- [x] Per-round medians reported (dependence check)
- [ ] Full harness source in `harness/` (planned)
- [ ] Raw data in `measurements/Study_B_Handshake_CPU/raw/` (planned)
- [ ] Bootstrap script in `harness/scripts/bootstrap.py` (planned)

---

## A.6 Non-reproducible elements

| Element | Reason |
|---|---|
| Network latency | No real network was used (memory BIOs only) |
| Cross-machine variation | Single VM, shared host, no frequency control |
| ML-DSA authentication | Not measured (sizes only, from FIPS 204) |
| Long-run drift | 30,000 handshakes per group, 3 rounds — captures short-term drift only |

---

*Cross-reference: Paper v0.1.0, Section 5.2, Table 3.*
