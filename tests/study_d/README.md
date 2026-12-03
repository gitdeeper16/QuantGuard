# Study D — Analytical Wire-Size + TCP-Flight Model

**Paper:** §5.5, Appendix A.3
**Evidentiary label:** [A] — computed from published sizes + [M] values

## What this study computes

Wire-size model that extends measurements to:
- ML-DSA certificate chains (FIPS 204 sizes)
- Three network profiles (initial window of 10 segments)

## Key results (from paper)

| Item | Value | Label |
|---|---|---|
| Hybrid client flight | 1,216 B (1,184 + 32) | [C] |
| Hybrid server flight (ECDSA P-256) | 1,120 B (1,088 + 32) | [C] |
| Measured client flight | 1,379 B | [M] |
| Measured server flight | 1,845 B | [M] |
| ML-DSA-65 two-cert server flight | 15.7 kB | [A] |
| TCP initial window (10 segments) | 14.5 kB | [C] |

**Key finding:** ML-DSA-65 two-cert chain (15.7 kB) exceeds 14.5 kB initial window → may require extra round trip.

## Tests

| File | Purpose | Status |
|---|---|:---:|
| `test_wire_size.py` | Verify flight sizes | 🔲 |
| `test_ml_dsa_chain.py` | Verify ML-DSA-65 15.7 kB | 🔲 |
| `test_tcp_window.py` | Verify 15.7 kB > 14.5 kB | 🔲 |

## Status

🔲 Tests not yet implemented.
