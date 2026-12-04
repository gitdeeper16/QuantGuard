# QuantGuard — Project Status

**Version:** v0.2.0
**Date:** 2026-12-04
**Status:** Research Papers v0.1.0 (Part I) + v0.2.0 (Part II) Complete — 108/108 Tests Passing — Harness Ready — Integrated Model Not Authorized

---

## 1. Project State

QuantGuard has completed **two research cycles**:

- **Part I (v0.1.0)** — TLS 1.3 handshake measurements, corrected hybrid-security bound, wire-size model, Mosca margin.
- **Part II (v0.2.0)** — QUIC, 0-RTT resumption, constrained networks, side-channel timing tests.

The project currently combines:

1. **Two completed working drafts:**
   - `QuantGuard_Research_Paper_v0.1.0.pdf` (December 2026) — Part I.
   - `QuantGuard_Research_Paper_v0.2.0.pdf` (December 2026) — Part II.
   Both report measured, analytical, illustrative, and cited results under a strict evidentiary-label system.
2. **A reproducible measurement harness** — OpenSSL 3.0.13 + oqs-provider, with raw data archived under `measurements/` (Part I) and `measurements/Study_E/F/J/` + `measurements/Part_II_Models/` (Part II).
3. **An authorization gate** — no new implementation or simulation of an integrated framework is authorized until Reviews A–D close and Protocol v0.2 is published.

**What does not exist yet:** peer review, independent replication, network-level measurements, ML-DSA authentication by measurement, or integrated framework implementation.

---

## 2. Research Axes

| Axis | Description | Paper section | Status |
|:-:|---|---|:-:|
| **A1 — Assessment** | Cryptographic inventory, vulnerability, hybrid-security bound | Part I §3, §4, App. B | ✅ Covered |
| **A2 — Monitoring & Measurement** | Reproducible TLS 1.3 benchmarks, negotiation behavior | Part I §5, App. A | ✅ Covered |
| **A3 — Protection & Architecture** | Crypto-agile architecture, transition planning | Part I §6 | ✅ Covered |
| **A4 — Coupling & Case Studies** | Mosca margin, capacity planning, data-class ranking | Part I §4.2, §7 | ✅ Covered |
| **A5 — Experimental Evaluation** | Methodology, discrepancy register, side-channel tests | Part I §10, App. C; Part II §8 | ✅ Covered |

**Status:** All five axes have a paper-level treatment. **None has been independently validated.**

---

## 2.5 Test Suite Status

### Part I

| Study | Tests | Status |
|---|:-:|:-:|
| Study A — ML-KEM primitives | 10 | ✅ Pass |
| Study B — Handshake CPU | 11 | ✅ Pass |
| Study C — Negotiation | 13 | ✅ Pass |
| Study D — Wire size | 17 | ✅ Pass |
| **Part I total** | **53** | **✅ All pass** |

### Part II

| Study | Tests | Status |
|---|:-:|:-:|
| Study E — Resumption + 0-RTT | 19 | ✅ Pass |
| Study F — Replay | 6 | ✅ Pass |
| Study J — Side channel (dudect) | 8 | ✅ Pass |
| Models (QUIC/TTFB/LoRa/NB/Capacity/MCU/Orbit) | 22 | ✅ Pass |
| **Part II total** | **55** | **✅ All pass** |

**Grand total: 108 tests, all passing.**

Run: `python3 -m pytest tests/ -q`
Last run: 2026-12-04 — 108 passed in 0.78s

---

## 3. Protocol Status

QuantGuard follows **review-first** development: design, documentation, and measurement precede any integrated implementation.

| Component | Status |
|---|---|
| Paper Part I (v0.1.0) | ✅ Complete |
| Paper Part II (v0.2.0) | ✅ Complete |
| Measurements (Part I) | ✅ Archived (2.2 MB) |
| Measurements (Part II) | ✅ Archived (6 CSV + 17 TXT + p2.json) |
| Figures (Part I) | ✅ 9 conceptual [I] + 6 paper = 15 |
| Figures (Part II) | ✅ 8 measured [M] (`g_*.png`) |
| Tests (Part I) | ✅ 53 pass |
| Tests (Part II) | ✅ 55 pass |
| Protocol v0.1 | ✅ Template only |
| Protocol v0.2 | 🔲 Not started |

---

## 4. Authorization State

> **New implementation and simulation of the integrated framework remain unauthorized until Protocol v0.2 is published.**

Three separate matters:

1. **Existing records.** Papers v0.1.0 + v0.2.0 + measurements + figures + tests (108) are complete.
2. **Protocol v0.2.** Not yet drafted.
3. **New implementation.** Requires Protocol v0.2 published.

---

## 5. Fixed Decisions

| ID | Decision | Paper reference |
|:-:|---|---|
| **Q1** | Project name: QuantGuard | — |
| **Q2** | Scope: assessment, monitoring, protection (PQC) | Part I §1.3 |
| **Q3** | Development: review-first | Part I §1.2, README |
| **Q4** | Hybrid bound: min-combiner (Eq. 4), not sum | Part I §3.3 |
| **Q5** | Evidentiary labels: [M] / [A] / [I] / [C] | Part I §1, all tables |

Q1–Q3 were fixed in v0.0.1. Q4–Q5 were fixed in v0.1.0. No new decisions in v0.2.0.

---

## 6. Identifiers

| Resource | Identifier | Status |
|---|---|---|
| GitHub | [gitdeeper16/QuantGuard](https://github.com/gitdeeper16/QuantGuard) | ✅ Active |
| Zenodo Part I DOI | [10.5281/zenodo.24766430](https://doi.org/10.5281/zenodo.24766430) | ✅ Reserved |
| Zenodo Part II DOI | [10.5281/zenodo.24807085](https://doi.org/10.5281/zenodo.24807085) | ✅ Reserved |
| OSF DOI | [10.17605/OSF.IO/W4S7Y](https://doi.org/10.17605/OSF.IO/W4S7Y) | ✅ Reserved |
| Figshare DOI | [10.6084/m9.figshare.35203780](https://doi.org/10.6084/m9.figshare.35203780) | ✅ Reserved |
| ORCID (PI) | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) | ✅ Active |
| License | CC-BY-4.0 (docs) / MIT (code) | ✅ In `LICENSE` |
| Netlify | [quantguard.netlify.app](https://quantguard.netlify.app) | ✅ Live (v0.1.0 content) |

---

## 7. Paper v0.1.0 — Summary of results (Part I)

| Result | Value | Label | Section |
|---|---|:-:|:-:|
| Hybrid CPU delta vs. X25519 | +72 µs median (+12%) | [M] | §5.4 |
| 95% bootstrap interval | 71–74 µs | [M] | §5.4 |
| Wire overhead (client) | +1,176 B | [M] | §5.4 |
| Wire overhead (server) | +1,087 B | [M] | §5.4 |
| Extra round trip (ECDSA leaf) | None (10-segment window) | [M] | §5.5 |
| Extra round trip (HRR) | +1 RTT (5 flights vs. 3) | [M] | §5.4 |
| ML-DSA-65 two-cert chain | 15.7 kB server flight | [A] | §5.5 |
| 15–28% latency penalty claim | Not reproduced | [M] | §5.6 |

---

## 8. Paper v0.2.0 — Summary of results (Part II)

| Result | Value | Label | Section |
|---|---|:-:|:-:|
| Hybrid delta (full) | +176 / +176 / +196 µs per run | [M] | §5.1 |
| Hybrid delta (resume) | +161 / +161 / +178 µs | [M] | §5.1 |
| Hybrid delta (0-RTT) | +168 / +167 / +183 µs | [M] | §5.1 |
| Resumed hybrid vs full X25519 | 547 µs < 650 µs (cheaper) | [M] | §5.1 |
| 0-RTT CPU vs full hybrid | 586 µs (−31%) | [M] | §5.1 |
| 0-RTT replay — anti-replay ON | 0/10 accepted | [M] | §5.3 |
| 0-RTT replay — anti-replay OFF | 10/10 accepted | [M] | §5.3 |
| QUIC budget for hybrid | 7,200 B (vs 14,480 B IW10) | [A] | §4 |
| ML-DSA-65 2-cert over QUIC | 2 rounds (vs 1 over TCP) | [A] | §4 |
| dudect exp0 (valid ct) | no leak, \|t\| ≤ 2.93 | [M] | §8.2 |
| dudect exp1 (invalid ct) | unresolved (−10.45 / −4.69 cropped) | [M] | §8.2 |
| dudect exp2 (positive control) | \|t\| > 10,000 | [M] | §8.2 |
| LoRa EU868 DR0, 16 kB | 862 s airtime | [A] | §6.2 |

---

## 9. Known gaps (to be addressed)

| Gap | Priority | Target version |
|---|:-:|---|
| Independent replication | 🔴 High | v0.3.0 |
| Peer review | 🔴 High | v0.3.0 |
| Protocol v0.2 draft | 🟡 Medium | v0.3.0 |
| Side-channel experiment 1 (invalid ct) | 🟡 Medium | v0.3.0 |
| Website: add Part II content | 🟡 Medium | v0.2.1 |
| `CITATION.cff`: add Part II DOI | 🟢 Low | v0.2.1 |
| `pyproject.toml`: bump version to 0.2.0 | 🟢 Low | v0.2.1 |

---

## 10. Change Log

| Version | Date | Change |
|---|---|---|
| 0.0.1 | 2026-11-30 | Project initialized; research framework documented; axis structure defined; authorization principle recorded |
| 0.1.0 | 2026-12-03 | Part I complete: corrected hybrid bound; TLS 1.3 measurements; 5 axes at paper level; Q4–Q5; 53 tests |
| 0.2.0 | 2026-12-04 | Part II complete: QUIC, 0-RTT, constrained networks, side channels; Studies E/F/J; 8 measured figures; Paper II PDF (25 pages); 55 new tests (108 total); 3 new threats (T7, T8) |

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
