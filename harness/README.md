# Harness

Measurement tools for reproducing paper v0.1.0, Section 5.

## Contents

| File | Purpose | Status |
|---|---|:---:|
| `Makefile` | Build (`gcc -O2`) | ✅ |
| `tls13_handshake_bench.c` | Main C harness | ✅ |
| `scripts/run_study_a.sh` | liboqs `speed_kem` runs | ✅ |
| `scripts/run_study_b.sh` | 30,000 handshakes × 3 groups | ✅ |
| `scripts/run_study_c.sh` | 3 negotiation scenarios | ✅ |
| `scripts/bootstrap.py` | Percentile bootstrap (4,000 resamples) | ✅ |
| `configs/openssl_3.0.13.conf` | OpenSSL config | ✅ |
| `configs/oqs_provider.conf` | oqs-provider config | ✅ |

## Build

```bash
make
```

Dependencies

· OpenSSL 3.0.13 (system)
· oqs-provider (commit bad5f86)
· liboqs 0.18.0-dev (commit 43f2367)
· gcc 13.3, make

See docs/manuscript/appendices/Appendix_A_Reproducibility.md.

Run

```bash
make
./tls13_handshake_bench --group X25519MLKEM768 --iters 30000
```

Status

✅ Harness complete. Raw data collection scripts ready.
