# Changelog

All notable changes to QuantGuard are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.2.0] — 2026-12-04

### Added — Research Paper Part II
- **`QuantGuard_Research_Paper_v0.2.0.pdf`** — 25-page working draft:
  - Title: *Post-Quantum Transition in TLS 1.3 and QUIC: A Measurement-Driven Performance Analysis*
  - DOI: `10.5281/zenodo.24807085`
  - 10 sections + 2 appendices
  - 8 measured figures (`g_resume`, `g_replay`, `g_side`, `g_timing`, `g_quic`, `g_ttfb`, `g_cap`, `g_constr`)

### Added — Part II Studies
- **Study E (Resumption + 0-RTT):** 27,000 handshakes (3 modes × 3 runs × 3,000); hybrid delta 160–195 µs
- **Study F (Replay):** anti-replay ON = 0/10 accepted; OFF = 10/10 accepted (OpenSSL default); stateful = 0/10
- **Study J (Side-channel, dudect):** 400,000 measurements; experiment 0 no leak, experiment 1 unresolved, positive control detects

### Added — Part II Analytical Models
- **QUIC anti-amplification:** 7,200 B budget vs IW10 14,480 B; every ML-DSA chain needs ≥2 rounds
- **TTFB by network:** Terrestrial / LEO / MEO / GEO
- **LoRa / NB-IoT:** 16 kB server flight at DR0 = 862 s airtime
- **MCU masking:** 3.5× cycle cost (from [C])
- **Orbit:** LEO 550 km, MEO 8,062 km, GEO 35,786 km

### Added — Part II Measurements Structure
- `measurements/Study_E_Resumption_0RTT/` (`raw/`, `processed/`, `code/`)
- `measurements/Study_F_Replay/` (`raw/`, `processed/`, `code/`)
- `measurements/Study_J_SideChannel/` (`raw/`, `processed/`, `code/`)
- `measurements/Part_II_Models/` (8 Python scripts + `out/p2.json`)
- 8 figures added to `figures/` (`g_*.png`)

### Added — Part II Tests
- **`tests/part_ii/`** — 55 validation tests across 3 studies + models:
  - `study_e/test_resumption.py` (19 tests)
  - `study_f/test_replay.py` (6 tests)
  - `study_j/test_sidechannel.py` (8 tests)
  - `test_models.py` (22 tests: QUIC, TTFB, LoRa, NB-IoT, Capacity, MCU, Orbit)
- **Total**: 108 tests (53 Part I + 55 Part II), all passing

### Changed
- `README.md`: Part II findings, studies, structure, figures, citation
- `INVENTORY.md`: Part II measurements, tests, figures, identifiers
- Version bumped to 0.2.0
- `netlify/public/index.html`: replaced with English research content (was DeepSpace)
- `pyproject.toml`: added `pythonpath = ["."]` for pytest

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
- **`docs/manuscript/appendices/`** — 6 appendices (A–F)
- **`docs/decisions/`** — 5 decision records (Q1–Q5)
- **`docs/protocol/`** — `Protocol_v0.1_Template.md` (specification template, not adopted)

### Added — Harness
- **`harness/Makefile`** — build with gcc -O2
- **`harness/tls13_handshake_bench.c`** — main C harness
- **`harness/scripts/`** — run_study_a/b/c.sh, bootstrap.py
- **`harness/configs/`** — openssl_3.0.13.conf, oqs_provider.conf

### Added — Measurements structure
- **`measurements/README.md`** — overview
- **`measurements/Study_A_Primitives/`** through **`Study_D_Analytical/`**
- Raw data directories populated

### Added — Analysis
- **`analysis/mosca_margin.py`** — Figure 4
- **`analysis/capacity_planning.py`** — Section 7.2
- **`analysis/wire_size_analysis.py`** — Section 5.5
- **`analysis/plots/plot_mlkem_primitives.py`** — Figure 5
- **`analysis/plots/plot_handshake_cpu.py`** — Figure 6

### Added — Tests
- **`tests/`** — 53 validation tests across 4 studies:
  - `tests/study_a/test_mlkem_timings.py` — 10 tests
  - `tests/study_b/test_handshake_cpu.py` — 11 tests
  - `tests/study_c/test_negotiation.py` — 13 tests
  - `tests/study_d/test_wire_size.py` — 17 tests
  - `tests/fixtures/constants.py`, `tests/fixtures/paper_values.py`, `tests/conftest.py`
- **All 53 tests pass**

### Added — Root files
- **`README.md`**, **`PROJECT_STATUS.md`**, **`CHANGELOG.md`**, **`AUTHORS.md`**, **`CITATION.cff`**, **`INVENTORY.md`**, **`requirements.txt`**, **`LICENSE`**, **`.gitignore`**

### Changed
- `README.md`: shifted from "research design framework" to "measurement-driven research"
- `AUTHORS.md`: expanded with contributions and citation
- `INVENTORY.md`: rewritten for QuantGuard (was DeepSpace)
- `CITATION.cff`: fixed YAML validity
- `PROJECT_STATUS.md`: aligned with paper v0.1.0

### Removed
- `archive/` directory
- `docs/decisions/decision_log.md` (leftover)
- `docs/protocol/v0.1_specification_template.md` (leftover)

### Fixed
- `CITATION.cff`: YAML syntax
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
