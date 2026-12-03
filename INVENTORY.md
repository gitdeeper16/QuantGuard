# Project Inventory — QuantGuard v0.1.0

**Project:** QuantGuard — A Measurement-Driven Research Framework for Post-Quantum Cryptographic Transition
**Version:** v0.1.0
**Date:** 2026-12-03
**Author:** Samir Baladi
**License:** CC-BY-4.0

---

## Identifiers

| Resource | Identifier |
|---|---|
| Zenodo DOI | `10.5281/zenodo.24766430` |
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
| `README.md` | Project overview, scope, status |
| `PROJECT_STATUS.md` | Detailed project state, test status, authorization record |
| `CHANGELOG.md` | Version history |
| `CITATION.cff` | Machine-readable citation |
| `LICENSE` | CC-BY-4.0 |
| `AUTHORS.md` | Author information |
| `INVENTORY.md` | This file |
| `OSF_REGISTRATION.md` | OSF pre-registration record (34 KB) |
| `MANIFEST.in` | Source distribution manifest |
| `pyproject.toml` | Build configuration (setuptools>=77, PEP 621/639) |
| `requirements.txt` | Python dependencies (36 lines, 8 groups) |
| `.gitignore` | Git ignore patterns |

---

## Directories

| Directory | Contents | Status |
|---|---|:---:|
| `docs/manuscript/` | Paper PDF + appendices (A–F) | ✅ |
| `docs/manuscript/appendices/` | A–F + README_scripts.txt | ✅ |
| `docs/manuscript/figures/` | 15 paper figures (f_*.png) | ✅ |
| `docs/protocol/` | Protocol v0.1 template | ✅ |
| `docs/decisions/` | Q1–Q5 decision log (5 files) | ✅ |
| `measurements/` | Studies A–D structure + READMEs | ✅ |
| `harness/` | Measurement tools (C harness, scripts, configs) | ✅ |
| `analysis/` | Analysis scripts + plots | ✅ |
| `src/quantguard/` | Python package (import name) | ✅ |
| `tests/` | 53 validation tests (study_a/b/c/d) | ✅ |
| `figures/conceptual/` | 9 conceptual figures (Figure_01–09) | ✅ |
| `design/` | Architecture, threat model | 🔲 |
| `data/` | External data | 🔲 |
| `results/` | Processed results | 🔲 |
| `logs/` | Execution traces | 🔲 |
| `netlify/` | QuantGuard website (index, documentation, dashboard, reports) | ✅ |
| `netlify/public/assets/` | 9 conceptual figures (for web) | ✅ |
| `dist/` | Built packages (wheel + sdist) | ✅ |

---

## Documentation

### Paper
| File | Purpose |
|---|---|
| `docs/manuscript/QuantGuard_Research_Paper_v0.1.0.pdf` | Full working draft |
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

## Measurements

| Directory | Study | Status |
|---|---|:---:|
| `measurements/Study_A_Primitives/` | ML-KEM primitive costs (§5.3) | ✅ raw data collected |
| `measurements/Study_B_Handshake_CPU/` | 30,000 handshakes (§5.4) | ✅ raw data collected |
| `measurements/Study_C_Negotiation/` | 3,000 × 3 scenarios (§5.4) | ✅ raw data collected |
| `measurements/Study_D_Analytical/` | Wire-size model (§5.5) | ✅ output ready |

---

## Analysis

| File | Purpose | Paper |
|---|---|---|
| `analysis/mosca_margin.py` | Figure 4 | §4.2 |
| `analysis/capacity_planning.py` | Capacity planning | §7.2 |
| `analysis/wire_size_analysis.py` | Flight sizes | §5.5 |
| `analysis/plots/plot_mlkem_primitives.py` | Figure 5 | §5.3 |
| `analysis/plots/plot_handshake_cpu.py` | Figure 6 | §5.4 |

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

## Tests

| File | Tests | Status |
|---|:-:|:---:|
| `tests/study_a/test_mlkem_timings.py` | 10 | ✅ |
| `tests/study_b/test_handshake_cpu.py` | 11 | ✅ |
| `tests/study_c/test_negotiation.py` | 13 | ✅ |
| `tests/study_d/test_wire_size.py` | 17 | ✅ |
| **Total** | **53** | **✅ All pass** |

Test fixtures:
| File | Purpose |
|---|---|
| `tests/fixtures/constants.py` | FIPS 203/204, RFC 7748/6928 |
| `tests/fixtures/paper_values.py` | All measured values from paper |
| `tests/conftest.py` | pytest markers |

---

## Website (`netlify/public/`)

| File | Purpose |
|---|---|
| `index.html` | Home (hero, status, question, axes, Q1–Q5, findings, quickstart, 9 figures, OSF, appendices, requirements, non-claims, citation) |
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
| 0.1.0 | 2026-12-03 | Research paper v0.1.0 complete; 5 axes covered; 53 tests passing; harness/measurements/analysis populated; PyPI published (`pqguard` v0.1.0); website (4 pages) built with new color palette; all mirrors active |
| 0.0.1 | 2026-11-30 | Initial placeholder (empty project) |

---

## Known issues

| Issue | Priority | Target |
|---|:-:|---|
| Raw data collected but not yet analyzed | 🟡 Medium | v0.1.1 |
| Figures 4–6 in paper generated from data | ✅ Done | v0.1.0 |
| Protocol v0.2 not started | 🟡 Medium | v0.2.0 |
| Reviews A–D not started | 🔴 High | v0.2.0 |
| Independent replication not started | 🔴 High | v0.2.0 |
| Peer review not started | 🔴 High | v0.2.0 |

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance · CC-BY-4.0
