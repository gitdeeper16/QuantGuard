# Appendix E — Glossary and Notation

> **Source:** Paper v0.1.0, Appendix E
> **Purpose:** Define terms and notation used throughout the paper.

---

## E.1 Terms

| Term | Meaning in this paper |
|---|---|
| **Hybrid group** | The TLS 1.3 key-exchange group `X25519MLKEM768`: an ML-KEM-768 encapsulation and an X25519 exchange run together; their shared secrets are concatenated and enter one key schedule. |
| **Flight** | The bytes one side sends before it must wait for the other (TLS records, headers included). |
| **Handshake CPU** | Thread CPU time spent inside the TLS library on one side, summed over the handshake calls of that side. Excludes network and kernel. |
| **Margin** | The Mosca margin `X + Y − Z` in years; positive means data protected today can be exposed before it stops mattering. |
| **Source tier** | Reference tier: **B** = record located by search or fetch in this session; **R** = recalled standard work that was not re-fetched; **S** = same author. |
| **[TBD]** | An item the author must supply or confirm. |
| **CRQC** | Cryptographically relevant quantum computer. |
| **HNDL** | Harvest now, decrypt later. |
| **PQC** | Post-quantum cryptography. |
| **KEM** | Key-encapsulation mechanism. |
| **HRR** | HelloRetryRequest (TLS 1.3). |

---

## E.2 Evidentiary labels

| Label | Meaning |
|:---:|---|
| **[M]** | Measured — produced by running code for this paper. |
| **[A]** | Analytical — computed from published parameter sizes or from [M] values with a stated model. |
| **[I]** | Illustrative — built on assumptions that are written down and are not data about any real organisation. |
| **[C]** | Cited — taken from a source in the reference list. |

---

## E.3 Notation

| Symbol | Meaning |
|:---:|---|
| `X` | Time the data must stay confidential (years). |
| `Y` | Time needed to migrate the system (years). |
| `Z` | Time until a CRQC exists (years). |
| `M` | Mosca margin: `X + Y − Z`. |
| `q` | Modulus (ML-KEM: 3329). |
| `R_q` | Polynomial ring `Z_q[X]/(X^256 + 1)`. |
| `k` | Module rank (ML-KEM-768: 3). |
| `n` | Polynomial degree (ML-KEM: 256). |
| `η` | Centred binomial noise parameter (ML-KEM-768: 2). |
| `ss_pq` | Post-quantum shared secret. |
| `ss_dh` | Classical (Diffie-Hellman) shared secret. |
| `K_hs` | Handshake secret. |
| `Adv_Hyb` | Advantage of adversary against hybrid combiner. |
| `Adv_cl` | Advantage against classical component. |
| `Adv_pq` | Advantage against post-quantum component. |
| `Adv_KDF` | Advantage against KDF. |

---

## E.4 TLS 1.3 groups

| Group | Type | Client share | Server share |
|---|---|---:|---:|
| `X25519` | Classical | 32 B | 32 B |
| `mlkem768` | PQ only | 1,184 B | 1,088 B |
| `X25519MLKEM768` | Hybrid | 1,184 + 32 = 1,216 B | 1,088 + 32 = 1,120 B |

---

*Cross-reference: Paper v0.1.0, Table 1.*
