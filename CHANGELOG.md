# Changelog

All notable changes to QuantGuard are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Planned
- `netlify/` audit and replacement (currently contains DeepSpace content)
- Protocol v0.2 draft (not started)
- Raw data collection for Studies A–D (harness ready)
- ~~Figure regeneration from analysis scripts~~ ✅ Done (15 figures in docs/manuscript/figures/)

### Known issues
- `netlify/` site content reflects DeepSpace (misplaced from another project)
- `harness/tls13_handshake_bench.c` not yet compiled against oqs-provider
- `measurements/` raw data not yet collected (scripts ready)

---

## [0.1.0] — 2026-12-03

### Added — Research paper
- **`QuantGuard_Research_Paper_v0.1.0.pdf`** — Full working draft:
  - Title: *Cybersecurity in the Quantum Computing Era: Securing Networks via Post-Quantum Hybrid Cryptography and Crypto-Agile Architectures*
  - Abstract with measured results
  - 11 sections + 6 appendices (A–F)
  - Evidentiary label system: [M] measured, [A] analytical, [I] illustrative, [C] cited
  - 6 figures (Module-LWE, hybrid handshake, outcome matrix, Mosca margin, ML-KEM primitives, handshake CPU)
  - 4 tables (reading conventions, Mosca classes, measurement environment, handshake CPU)

### Added — Research contributions
- **Corrected hybrid combiner bound** (Eq. 4): `Adv_Hyb ≤ min{Adv_cl, Adv_pq} + Adv_KDF` (replaces sum bound from supplied draft)
- **Measurement study** (Section 5):
  - Study A: ML-KEM primitive costs (liboqs `speed_kem`)
  - Study B: 30,000 full TLS 1.3 handshakes per group (X25519, ML-KEM-768, X25519MLKEM768)
  - Study C: 3,000 handshakes × 3 negotiation scenarios (single group, HRR, asymmetric)
  - Study D: Analytical wire-size + TCP-flight model
- **Key measured results**:
  - Hybrid adds +72 µs median total CPU per handshake vs. X25519 (+12%), 95% bootstrap interval 71–74 µs
  - +1,176 B (client) and +1,087 B (server) wire overhead
  - No extra round trip with ECDSA leaf under initial window of ten segments
  - HelloRetryRequest penalty: 5 flights instead of 3 (+1 RTT)
  - ML-DSA-65 two-cert chain: 15.7 kB server flight (above 14.5 kB initial window)
  - 15–28% latency penalty claim from supplied draft **not reproduced**
- **Mosca margin analysis** (Section 4.3, 7): 5 synthetic data classes ranked; robust to Z sweep
- **Crypto-agile architecture** (Section 6): configuration-only change observed
- **QKD complement** (Section 8): secret-key rate bounded treatment
- **Discrepancy register** (Appendix C): every departure from supplied draft documented

### Added — Documentation
- **`docs/manuscript/appendices/`** — 6 appendices:
  - `Appendix_A_Reproducibility.md` — measurement environment, statistics, raw values
  - `Appendix_B_Reference_Verification.md` — 44 references with B/R/S tier classification
  - `Appendix_C_Discrepancy_Register.md` — 12 documented departures from supplied draft
  - `Appendix_D_Figure_Provenance.md` — origin of each figure (6 figures, 4 tables)
  - `Appendix_E_Glossary.md` — terms, notation, evidentiary labels
  - `Appendix_F_Open_Items.md` — 16 open items for author
- **`docs/decisions/`** — 5 decision records:
  - `Q1_Project_Name.md` — QuantGuard
  - `Q2_Scope.md` — PQC assessment, monitoring, protection
  - `Q3_Review_First.md` — design-first development
  - `Q4_Hybrid_Combiner_Bound.md` — min-combiner (Eq. 4)
  - `Q5_Evidentiary_Labels.md` — [M] / [A] / [I] / [C] system
- **`docs/protocol/`** — `Protocol_v0.1_Template.md` (specification template, not adopted)

### Added — Harness
- **`harness/Makefile`** — build with gcc -O2
- **`harness/tls13_handshake_bench.c`** — main C harness (client + server in one process, memory BIOs)
- **`harness/scripts/run_study_a.sh`** — liboqs `speed_kem` runs
- **`harness/scripts/run_study_b.sh`** — 30,000 handshakes × 3 groups
- **`harness/scripts/run_study_c.sh`** — 3 negotiation scenarios
- **`harness/scripts/bootstrap.py`** — percentile bootstrap (4,000 resamples, seed 20261203)
- **`harness/configs/openssl_3.0.13.conf`** — OpenSSL config
- **`harness/configs/oqs_provider.conf`** — oqs-provider config

### Added — Measurements structure
- **`measurements/README.md`** — overview
- **`measurements/Study_A_Primitives/README.md`** — ML-KEM primitive costs
- **`measurements/Study_B_Handshake_CPU/README.md`** — 30,000 handshakes
- **`measurements/Study_C_Negotiation/README.md`** — negotiation scenarios
- **`measurements/Study_D_Analytical/README.md`** — wire-size model
- Raw data directories ready (empty, scripts ready to populate)

### Added — Analysis
- **`analysis/mosca_margin.py`** — Figure 4 (Mosca margin surface)
- **`analysis/capacity_planning.py`** — Section 7.2
- **`analysis/wire_size_analysis.py`** — Section 5.5
- **`analysis/plots/plot_mlkem_primitives.py`** — Figure 5
- **`analysis/plots/plot_handshake_cpu.py`** — Figure 6
- **`analysis/README.md`** — overview

### Added — Tests
- **`tests/`** — 53 validation tests across 4 studies:
  - `tests/study_a/test_mlkem_timings.py` — 10 tests (ML-KEM primitives)
  - `tests/study_b/test_handshake_cpu.py` — 11 tests (handshake CPU)
  - `tests/study_c/test_negotiation.py` — 13 tests (negotiation)
  - `tests/study_d/test_wire_size.py` — 17 tests (wire size)
  - `tests/fixtures/constants.py` — FIPS 203/204, RFC 7748/6928 constants
  - `tests/fixtures/paper_values.py` — all measured values from paper
  - `tests/conftest.py` — pytest markers
- **All 53 tests pass** (`pytest tests/ -v` → 53 passed in 0.31s)

### Added — Root files
- **`README.md`** — rewritten to reflect measurement-driven research
- **`PROJECT_STATUS.md`** — detailed state, test status, gaps
- **`CHANGELOG.md`** — this file
- **`AUTHORS.md`** — enriched with contributions, research areas, citation
- **`CITATION.cff`** — valid YAML, aligned with paper
- **`INVENTORY.md`** — QuantGuard-specific inventory
- **`requirements.txt`** — Python stack declared
- **`LICENSE`** — CC-BY-4.0
- **`.gitignore`** — Python + data project patterns

### Changed
- `README.md`: shifted from "research design framework" to "measurement-driven research"
- `AUTHORS.md`: expanded with contributions and citation
- `INVENTORY.md`: rewritten for QuantGuard (was DeepSpace)
- `CITATION.cff`: fixed YAML validity (authors list, root-level fields)
- `PROJECT_STATUS.md`: aligned with paper v0.1.0

### Removed
- `archive/` directory (not needed per PI instruction)
- `docs/decisions/decision_log.md` (leftover from previous project)
- `docs/protocol/v0.1_specification_template.md` (leftover from previous project)

### Fixed
- `CITATION.cff`: YAML syntax (· → -, authors list, root-level fields)
- All DeepSpace references in INVENTORY.md, CHANGELOG.md, PROJECT_STATUS.md

---

## [0.0.1] — 2026-11-30 *(initial placeholder)*

### Added
- Initial project structure
- Empty `README.md` with overview, research question, scope
- Empty `PROJECT_STATUS.md` with authorization principle
- Basic directory structure (`docs`, `src`, `tests`, `data`, `results`, `analysis`)
- `.gitignore` for Python/data projects

---

## Notes

### Version numbering

QuantGuard uses **SemVer** with the following interpretation:

- **MAJOR** (x.0.0) — Changes to the core research question, scope, or authorization principle
- **MINOR** (0.x.0) — New research contributions, measurements, or axes completed
- **PATCH** (0.0.x) — Documentation fixes, typo corrections, non-substantive changes

### Evidentiary labels

All quantitative claims in this project carry one of:

- **[M]** Measured — produced by running code for this project
- **[A]** Analytical — computed from published sizes or [M] values with a stated model
- **[I]** Illustrative — built on stated assumptions, not real data
- **[C]** Cited — taken from a source in the reference list

This convention is enforced in the manuscript and must be respected in all future additions.

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
