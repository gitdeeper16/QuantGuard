# Appendix C — Discrepancy Register against the Supplied Draft

> **Source:** Paper v0.1.0, Appendix C
> **Purpose:** List every place where this paper departs from the supplied draft, with the reason.

---

## C.1 Register

| # | Item | Supplied draft | Paper v0.1.0 | Reason |
|:-:|---|---|---|---|
| 1 | **Hybrid combiner bound** | `Adv_Hyb ≤ Adv_PQC + Adv_Classic + Adv_KDF` | `Adv_Hyb ≤ min{Adv_cl, Adv_pq} + Adv_KDF` (Eq. 4) | Sum bound is vacuous when one component fails (Adv_classic ≈ 1), which is exactly the case the argument is about. Corrected form follows [21, 22]. |
| 2 | **ML-KEM-768 security category** | "192-bit classical / 128-bit quantum equivalent" | "NIST category 3, defined relative to AES-192 exhaustive search" | FIPS 203 [10] does not define a quantum-equivalent bit count; the supplied wording was not used. |
| 3 | **Hybrid operation cost** | 0.09–0.14 ms | Primitive costs: kg 7.9–8.3 µs, enc 8.5–9.7 µs, dec 11.4–12.1 µs (per operation) | Supplied figure was of the right order for a hybrid handshake with signatures, but not a primitive cost; Study A measures primitives. |
| 4 | **Handshake latency penalty** | 15–28% from congestion-window effects | **Not reproduced** | Measured: no extra round trip with ECDSA leaf under 10-segment window; HRR penalty is +1 RTT but not 15–28% in the measured setup. |
| 5 | **Figure 1 (Module-LWE)** | Lattice with no noise cloud | Lattice + noise cloud | The supplied figure did not illustrate the error vector that gives LWE its hardness. |
| 6 | **Figure 2 (Handshake flow)** | Not available as image | Redrawn with measured flight sizes | No image in supplied draft; redrawn from text + measurements. |
| 7 | **Figure 3 (Hybrid security)** | Venn diagram | 2×2 outcome matrix | Venn overlap suggested security requires *both* components; corrected form is "secure if at least one holds". |
| 8 | **Generic combiner form** | `K = KDF(k1 ∥ k2 ∥ ct1 ∥ ct2 ∥ ctx)` | TLS instantiation binds ct through transcript hash | The supplied draft wrote the generic form; TLS 1.3 does not pass ct directly to KDF. |
| 9 | **CPU figure source** | 10,000-iteration time series, no source | liboqs speed_kem runs, documented | Supplied figure had no data source; replaced with documented measurements. |
| 10 | **QKD treatment** | Implied as alternative | Complement, not substitute | QKD addresses a different problem; Section 8 treats only the secret-key rate formula. |
| 11 | **Protocol v0.2 status** | (not addressed) | Not yet published | Explicit status per paper methodology. |
| 12 | **Authorization status** | (not addressed) | Integrated model not authorized | Explicit per README authorization principle. |

---

## C.2 Corrections with no discrepancy

Items where the paper simply extends the supplied draft without contradiction:

- Measurement study (Section 5) — new material, not in draft
- Crypto-agile architecture (Section 6) — new material, not in draft
- Mosca margin case studies (Section 7) — new material, not in draft
- Appendices A, B, D, E, F — new material

---

## C.3 Unresolved items

| # | Item | Status |
|:-:|---|---|
| 1 | Exact CPU cost of X25519 in same harness (vs. OpenSSL `speed`) | Not measured |
| 2 | ML-DSA authentication measurement | Planned (not in this paper) |
| 3 | Network-level latency measurement | Out of scope (§1.3) |
| 4 | Independent replication | Not attempted |

---

*Cross-reference: Paper v0.1.0, Section 1.2 (Contributions), Section 3.3 (Bound).*
