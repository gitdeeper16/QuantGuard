# Project Inventory — QuantGuard v0.2.0

**Project:** QuantGuard — A Measurement-Driven Research Framework for Post-Quantum Cryptographic Transition
**Version:** v0.2.0
**Date:** 2026-12-04
**Author:** Samir Baladi
**License:** CC-BY-4.0

---

## Identifiers

| Resource | Identifier |
|---|---|
| Zenodo Part I DOI | `10.5281/zenodo.24766430` |
| Zenodo Part II DOI | `10.5281/zenodo.24807085` |
| Figshare DOI | `10.6084/m9.figshare.35203780` |
| OSF DOI | `10.17605/OSF.IO/W4S7Y` |
| PyPI | https://pypi.org/project/pqguard/ |
| GitHub | https://github.com/gitdeeper16/QuantGuard |
| GitLab | https://gitlab.com/gitdeeper16/QuantGuard |
| Gitea | https://gitea.com/gitdeeper16/QuantGuard |
| Codeberg | https://codeberg.org/gitdeeper16/QuantGuard |
| Bitbucket | https://bitbucket.org/gitdeeper16/quantguard |
| Website | https://quantguard.netlify.app |
| ORCID | 0009-0003-8903-0029 |

---

## Root files

| File | Purpose |
|---|---|
| `README.md` | Project overview, scope, status (Part I + Part II) |
| `PROJECT_STATUS.md` | Detailed project state, test status, authorization record |
| `CHANGELOG.md` | Version history (0.0.1 → 0.1.0 → 0.2.0) |
| `CITATION.cff` | Machine-readable citation |
| `LICENSE` | CC-BY-4.0 |
| `AUTHORS.md` | Author information |
| `INVENTORY.md` | This file |
| `OSF_REGISTRATION.md` | OSF pre-registration record (34 KB) |
| `MANIFEST.in` | Source distribution manifest |
| `pyproject.toml` | Build configuration (setuptools>=77, PEP 621/639, `pythonpath = ["."]`) |
| `requirements.txt` | Python dependencies (36 lines, 8 groups) |
| `.gitignore` | Git ignore patterns |

---

## Directories

| Directory | Contents | Status |
|---|---|:---:|
| `docs/manuscript/` | Paper I (v0.1.0) + Paper II (v0.2.0) + appendices | ✅ |
| `docs/manuscript/appendices/` | A–F + README_scripts.txt | ✅ |
| `docs/manuscript/figures/` | 15 paper figures (f_*.png) | ✅ |
| `docs/protocol/` | Protocol v0.1 template | ✅ |
| `docs/decisions/` | Q1–Q5 decision log (5 files) | ✅ |
| `measurements/` | Studies A–D (Part I) + E/F/J (Part II) + models | ✅ |
| `harness/` | Measurement tools (C harness, scripts, configs) | ✅ |
| `analysis/` | Analysis scripts + plots | ✅ |
| `src/quantguard/` | Python package (import name) | ✅ |
| `tests/` | 108 validation tests (53 Part I + 55 Part II) | ✅ |
| `figures/conceptual/` | 9 conceptual figures (Figure_01–09) | ✅ |
| `figures/g_*.png` | 8 measured figures (Part II) | ✅ |
| `design/` | Architecture, threat model | 🔲 |
| `data/` | External data | 🔲 |
| `results/` | Processed results | 🔲 |
| `logs/` | Execution traces | 🔲 |
| `netlify/` | QuantGuard website (index, documentation, dashboard, reports) | ✅ |
| `netlify/public/assets/` | 9 conceptual figures (for web) | ✅ |
| `dist/` | Built packages (wheel + sdist) | ✅ |

---

## Documentation

### Papers
| File | Purpose |
|---|---|
| `docs/manuscript/QuantGuard_Research_Paper_v0.1.0.pdf` | Part I — TLS 1.3 handshake measurements |
| `docs/manuscript/QuantGuard_Research_Paper_v0.2.0.pdf` | Part II — QUIC, 0-RTT, constrained networks, side channels |
| `docs/manuscript/appendices/Appendix_A_Reproducibility.md` | Measurement environment, statistics |
| `docs/manuscript/appendices/Appendix_B_Reference_Verification.md` | 44 references, tier classification |
| `docs/manuscript/appendices/Appendix_C_Discrepancy_Register.md` | 12 documented departures |
| `docs/manuscript/appendices/Appendix_D_Figure_Provenance.md` | Figure origins (15 figures) |
| `docs/manuscript/appendices/Appendix_E_Glossary.md` | Terms and notation |
| `docs/manuscript/appendices/Appendix_F_Open_Items.md` | 16 open items |
| `docs/manuscript/appendices/README_scripts.txt` | Scripts reference |

### Decisions
| File | Purpose |
|---|---|
| `docs/decisions/Q1_Project_Name.md` | QuantGuard |
| `docs/decisions/Q2_Scope.md` | PQC assessment, monitoring, protection |
| `docs/decisions/Q3_Review_First.md` | Review-driven development |
| `docs/decisions/Q4_Hybrid_Combiner_Bound.md` | Min-combiner (Eq. 4) |
| `docs/decisions/Q5_Evidentiary_Labels.md` | [M] / [A] / [I] / [C] |

### Protocol
| File | Purpose |
|---|---|
| `docs/protocol/Protocol_v0.1_Template.md` | Specification template (not adopted) |

---

## Harness

| File | Purpose |
|---|---|
| `harness/Makefile` | Build (gcc -O2) |
| `harness/tls13_handshake_bench.c` | Main C harness |
| `harness/tls13_handshake_bench_v2.c` | v2 harness |
| `harness/scripts/run_study_a.sh` | liboqs speed_kem runs |
| `harness/scripts/run_study_b.sh` | 30,000 handshakes × 3 groups |
| `harness/scripts/run_study_c.sh` | 3 negotiation scenarios |
| `harness/scripts/bootstrap.py` | Percentile bootstrap |
| `harness/configs/openssl_3.0.13.conf` | OpenSSL config |
| `harness/configs/oqs_provider.conf` | oqs-provider config |

---

## Measurements — Part I (TLS 1.3)

| Directory | Study | Status |
|---|---|:---:|
| `measurements/Study_A_Primitives/` | ML-KEM primitive costs (§5.3) | ✅ raw data collected |
| `measurements/Study_B_Handshake_CPU/` | 30,000 handshakes (§5.4) | ✅ raw data collected |
| `measurements/Study_C_Negotiation/` | 3,000 × 3 scenarios (§5.4) | ✅ raw data collected |
| `measurements/Study_D_Analytical/` | Wire-size model (§5.5) | ✅ output ready |

## Measurements — Part II (QUIC / 0-RTT / side channels)

| Directory | Study | Status |
|---|---|:---:|
| `measurements/Study_E_Resumption_0RTT/` | Resumption + 0-RTT (27,000 handshakes) | ✅ raw data collected |
| `measurements/Study_F_Replay/` | 0-RTT replay (30 tests) | ✅ raw data collected |
| `measurements/Study_J_SideChannel/` | dudect (400,000 measurements) | ✅ raw data collected |
| `measurements/Part_II_Models/` | QUIC, TTFB, LoRa, NB-IoT, Capacity, MCU, Orbit | ✅ output ready |

Part II Models files:
| File | Purpose |
|---|---|
| `measurements/Part_II_Models/p2_base.py` | Base helpers |
| `measurements/Part_II_Models/p2_build.py` | Build entry |
| `measurements/Part_II_Models/p2_c1.py` | Chapter 1 (intro + Study E) |
| `measurements/Part_II_Models/p2_c2.py` | Chapter 2 (QUIC + resumption) |
| `measurements/Part_II_Models/p2_c3.py` | Chapter 3 (side channels + constrained) |
| `measurements/Part_II_Models/p2_refs.py` | References |
| `measurements/Part_II_Models/p2model.py` | Analytical models (→ out/p2.json) |
| `measurements/Part_II_Models/figs_p2.py` | Figure generation |
| `measurements/Part_II_Models/oqs.cnf` | oqs-provider config |
| `measurements/Part_II_Models/README.txt` | Part II overview |
| `measurements/Part_II_Models/out/p2.json` | **All computed results** (8 KB) |

---

## Analysis

| File | Purpose | Paper |
|---|---|---|
| `analysis/mosca_margin.py` | Figure 4 | Part I §4.2 |
| `analysis/capacity_planning.py` | Capacity planning | Part I §7.2 |
| `analysis/wire_size_analysis.py` | Flight sizes | Part I §5.5 |
| `analysis/plots/plot_mlkem_primitives.py` | Figure 5 | Part I §5.3 |
| `analysis/plots/plot_handshake_cpu.py` | Figure 6 | Part I §5.4 |

---

## Python package (`src/quantguard/`)

| File | Purpose |
|---|---|
| `src/quantguard/__init__.py` | Package init |
| `src/quantguard/analyze_study_b.py` | Study B analysis |
| `src/quantguard/model_study_d.py` | Study D model |
| `src/quantguard/mosca_margin.py` | Mosca margin calculator |
| `src/quantguard/capacity_planning.py` | Capacity planning calculator |
| `src/quantguard/wire_size_analysis.py` | Wire-size calculator |
| `src/quantguard/py.typed` | PEP 561 marker |

---

## Tests — Part I

| File | Tests | Status |
|---|:-:|:---:|
| `tests/study_a/test_mlkem_timings.py` | 10 | ✅ |
| `tests/study_b/test_handshake_cpu.py` | 11 | ✅ |
| `tests/study_c/test_negotiation.py` | 13 | ✅ |
| `tests/study_d/test_wire_size.py` | 17 | ✅ |
| **Part I total** | **53** | **✅ All pass** |

## Tests — Part II

| File | Tests | Status |
|---|:-:|:---:|
| `tests/part_ii/study_e/test_resumption.py` | 19 | ✅ |
| `tests/part_ii/study_f/test_replay.py` | 6 | ✅ |
| `tests/part_ii/study_j/test_sidechannel.py` | 8 | ✅ |
| `tests/part_ii/test_models.py` | 22 | ✅ |
| **Part II total** | **55** | **✅ All pass** |

**Grand total**: **108 tests** (53 Part I + 55 Part II), all passing.

Test fixtures:
| File | Purpose |
|---|---|
| `tests/fixtures/constants.py` | FIPS 203/204, RFC 7748/6928 |
| `tests/fixtures/paper_values.py` | All measured values from Part I |
| `tests/part_ii/fixtures/constants.py` | All expected values from Part II (`p2.json` + TXT) |
| `tests/conftest.py` | pytest markers |

---

## Website (`netlify/public/`)

| File | Purpose |
|---|---|
| `index.html` | Home (English, research content: hero, status, question, axes, Q1–Q5, findings, quickstart, 9 figures, OSF, appendices, requirements, non-claims, citation) |
| `documentation.html` | Installation, quickstart, CLI, API, Q1–Q5, OSF, appendices, structure, reproducibility, testing, requirements, map, citation |
| `dashboard.html` | Metrics, studies, findings, figures, authorization, status, open items, decision |
| `reports.html` | Programme, findings, threats, OSF, appendices, map, citation |
| `project.json` | Machine-readable project data |
| `robots.txt` | Search engine rules |
| `sitemap.xml` | Sitemap (4 pages) |
| `assets/Figure_01–09.png` | 9 conceptual figures |

---

## Built packages (`dist/`)

| File | Size | Purpose |
|---|---|---|
| `pqguard-0.1.0-py3-none-any.whl` | 17 KB | Wheel |
| `pqguard-0.1.0.tar.gz` | 2.2 MB | Source distribution |

---

## Version history

| Version | Date | Notes |
|---|---|---|
| 0.2.0 | 2026-12-04 | Part II complete: Studies E/F/J (27,000 + 30 + 400,000 measurements); QUIC, TTFB, LoRa, NB-IoT, Capacity, MCU, Orbit models; 8 measured figures; 55 new tests (108 total); Paper Part II PDF (25 pages) |
| 0.1.0 | 2026-12-03 | Part I complete: Studies A–D; 53 tests; harness/measurements/analysis populated; PyPI published (`pqguard` v0.1.0); website (4 pages) built; all mirrors active |
| 0.0.1 | 2026-11-30 | Initial placeholder (empty project) |

---

## Known issues

| Issue | Priority | Target |
|---|:-:|---|
| Independent replication not started | 🔴 High | v0.3.0 |
| Peer review not started | 🔴 High | v0.3.0 |
| Protocol v0.2 not started | 🟡 Medium | v0.3.0 |
| Side-channel experiment 1 unresolved | 🟡 Medium | v0.3.0 |
| Website: add Part II content (currently v0.1.0) | 🟡 Medium | v0.2.1 |

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance · CC-BY-4.0
