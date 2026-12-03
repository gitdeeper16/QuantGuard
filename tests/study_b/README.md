# Study B — Full TLS 1.3 Handshake CPU

**Paper:** §5.4, Table 4, Figure 6, Appendix A.3
**Evidentiary label:** [M] — 30,000 handshakes per group

## What this study measures

Full TLS 1.3 handshake CPU time (client + server), for three groups:
- X25519 (classical)
- ML-KEM-768 (pure PQ)
- X25519MLKEM768 (hybrid)

## Expected values (from paper, Table 4)

| Group | Client (µs) | Server (µs) | Total (µs) | p5–p95 (µs) |
|---|---:|---:|---:|---|
| X25519 | 396 | 202 | 598 | 476–984 |
| ML-KEM-768 | 340 | 136 | 477 | 415–768 |
| X25519MLKEM768 | 425 | 246 | 670 | 575–1134 |

**Hybrid vs X25519 delta:**
- Median total: +72 µs
- 95% bootstrap CI: 71–74 µs
- Relative: +12%
- Probability (random hybrid > random X25519): 0.71

## Tests

| File | Purpose | Status |
|---|---|:---:|
| `test_handshake_cpu.py` | Verify CPU deltas | 🔲 |
| `test_bootstrap_ci.py` | Verify 71–74 µs CI | 🔲 |
| `test_median_ordering.py` | Verify ML < X < Hybrid | 🔲 |

## Status

🔲 Tests not yet implemented (raw data not yet in measurements/).
