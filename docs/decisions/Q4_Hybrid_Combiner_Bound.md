# Q4 — Hybrid Combiner Bound

**Decision:** The hybrid combiner advantage is bounded by:

```

Adv_Hyb ≤ min{Adv_cl, Adv_pq} + Adv_KDF     (Eq. 4)

```

**Date:** 2026-12-03

**Rationale:** The supplied draft used a sum bound:
```

Adv_Hyb ≤ Adv_PQC + Adv_Classic + Adv_KDF

```
A sum bound is at least 1 as soon as one component fails, so it is vacuous exactly in the case the argument is about (classical broken, PQ intact). The corrected form follows [21, 22] and states that the hybrid is secure **if at least one component is**.

**Reference:** Paper §3.3, Figure 3.

**Status:** Fixed (derived from paper).
