# Study A — ML-KEM Primitive Costs

**Paper:** §5.3, Figure 5, Appendix A.4
**Evidentiary label:** [M] — measured via liboqs `speed_kem`

## What this study measures

Timing of three ML-KEM parameter sets (512, 768, 1024) for:
- Key generation
- Encapsulation
- Decapsulation

## Expected values (from paper)

| Parameter set | Keygen (µs) | Encaps (µs) | Decaps (µs) |
|---|---:|---:|---:|
| ML-KEM-512 | 5.8 (avg of 2 runs) | 6.8 | 6.8 |
| ML-KEM-768 | 8.1 (avg) | 9.1 | 11.7 |
| ML-KEM-1024 | 11.7 | 11.9 | 13.6 |

**X25519 baseline:** ~30.8 µs (OpenSSL `speed`)

**Key claim (Figure 5):** The three ML-KEM operations together cost less than one X25519 scalar multiplication.

## Tests

| File | Purpose | Status |
|---|---|:---:|
| `test_mlkem_timings.py` | Verify timing claims | 🔲 |
| `test_x25519_baseline.py` | Verify X25519 is slower than ML-KEM | 🔲 |

## Dependencies

- liboqs 0.18.0-dev (commit 43f2367)
- OpenSSL 3.0.13

## Status

🔲 Tests not yet implemented (harness not yet populated).
