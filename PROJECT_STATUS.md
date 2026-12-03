# QuantGuard — Project Status

**Version:** v0.1.0
**Date:** 2026-12-03
**Status:** Research Paper v0.1.0 Complete — Tests Passing (53/53) — Harness Ready — Integrated Model Not Authorized

---

## 1. Project State

QuantGuard has completed its **first research cycle**: a working research paper
(v0.1.0) with reproducible measurements, a corrected hybrid-security bound, an
analytical wire-size model, and two case studies.

The project currently combines:

1. **A completed working draft** — `QuantGuard_Research_Paper_v0.1.0.pdf`
   (December 2026), reporting measured, analytical, illustrative, and cited
   results under a strict evidentiary-label system.
2. **A reproducible measurement harness** — OpenSSL 3.0.13 + oqs-provider,
   with raw data archived under `measurements/`.
3. **an authorization gate** — no new implementation or
   simulation of an integrated framework is authorized until Reviews A–D
   close and Protocol v0.2 is published.

**What does not exist yet:** peer review, independent replication,
network-level measurements, ML-DSA authentication by measurement, or
integrated framework implementation.

---

## 2. Research Axes

| Axis | Description | Paper section | Status |
|:-:|---|---|:-:|
| **A1 — Assessment** | Cryptographic inventory, vulnerability, hybrid-security bound | §3, §4, App. B | ✅ Covered (paper v0.1.0) |
| **A2 — Monitoring & Measurement** | Reproducible TLS 1.3 benchmarks, negotiation behavior | §5, App. A | ✅ Covered (paper v0.1.0) |
| **A3 — Protection & Architecture** | Crypto-agile architecture, transition planning | §6 | ✅ Covered (paper v0.1.0) |
| **A4 — Coupling & Case Studies** | Mosca margin, capacity planning, data-class ranking | §4.2, §7 | ✅ Covered (paper v0.1.0) |
| **A5 — Experimental Evaluation** | Methodology (L1/L2/L3), discrepancy register, threats to validity | §10, App. C | ✅ Covered (paper v0.1.0) |

**Status:** All five axes have a first paper-level treatment. **None has been
independently validated.**

---

## 2.5 Test Suite Status

| Study | Tests | Status |
|---|:-:|:-:|
| Study A — ML-KEM primitives | 10 | ✅ Pass |
| Study B — Handshake CPU | 11 | ✅ Pass |
| Study C — Negotiation | 13 | ✅ Pass |
| Study D — Wire size | 17 | ✅ Pass |
| **Total** | **53** | **✅ All pass** |

Run: `python3 -m pytest tests/ -v`
Last run: 2026-12-03 — 53 passed in 0.58s

---

## 3. Protocol Status

QuantGuard follows **review-first** development: design, documentation,
and measurement precede any integrated implementation.

| Component | Status |
|---|---|
| Paper v0.1.0 | ✅ Complete |
| Measurements | ✅ Archived (2.2 MB) |
| Figures (15) | ✅ Generated |
| Tests (53) | ✅ All pass |
| Protocol v0.1 | ✅ Template only |
| Protocol v0.2 | 🔲 Not started |

---

## 4. Authorization State

> **New implementation and simulation of the integrated framework remain
> unauthorized until Protocol v0.2 is published.**

Three separate matters:

1. **Existing records.** Paper v0.1.0 + measurements + figures + tests are complete.
2. **Protocol v0.2.** Not yet drafted.
3. **New implementation.** Requires Protocol v0.2 published.

---

## 5. Fixed Decisions

| ID | Decision | Paper reference |
|:-:|---|---|
| **Q1** | Project name: QuantGuard | — |
| **Q2** | Scope: assessment, monitoring, protection (PQC) | §1.3 |
| **Q3** | Development: review-first | §1.2, README |
| **Q4** | Hybrid bound: min-combiner (Eq. 4), not sum | §3.3 |
| **Q5** | Evidentiary labels: [M] / [A] / [I] / [C] | §1, all tables |

Q1–Q3 were fixed in v0.0.1. **Q4–Q5 are new in v0.1.0** and derive from the
paper.

---

## 6. Identifiers

| Resource | Identifier | Status |
|---|---|---|
| GitHub | [gitdeeper16/QuantGuard](https://github.com/gitdeeper16/QuantGuard) | ✅ Active |
| Zenodo DOI | [10.5281/zenodo.24766430](https://doi.org/10.5281/zenodo.24766430) | ✅ Reserved |
| ORCID (PI) | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) | ✅ Active |
| License | CC-BY-4.0 | ✅ In `LICENSE` |
| Netlify | `quantguard.netlify.app` (planned) | 🔲 Pending audit |

---

## 7. Paper v0.1.0 — Summary of results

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

## 8. Known gaps (to be addressed)

| Gap | Priority | Target version |
|---|:-:|---|
| `requirements.txt` empty | 🟡 Medium | v0.1.1 |
| `harness/` populated | ✅ Done | v0.1.0 |
| `docs/manuscript/` PDF present | ✅ Done | v0.1.0 |
| `netlify/` audit | 🟢 Low | v0.2.0 |
| `CITATION.cff` YAML valid | ✅ Done | v0.1.0 |

---

## 9. Change Log

| Version | Date | Change |
|---|---|---|
| 0.0.1 | 2026-11-30 | Project initialized; research framework documented; axis structure defined; authorization principle recorded |
| 0.1.0 | 2026-12-03 | Research paper v0.1.0 complete; corrected hybrid bound; measurements executed; 5 axes covered at paper level; Q4–Q5 added; review architecture restated; 53 tests passing; harness/analysis populated |

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
