# Study C — Negotiation Scenarios

**Paper:** §5.4, Section 5.1, Appendix A.3
**Evidentiary label:** [M] — 3,000 handshakes per scenario

## What this study measures

How group-list asymmetry affects handshake behavior.

## Scenarios (from paper)

| Scenario | Client offers | Server offers | Expected behavior |
|---|---|---|---|
| A | Hybrid only | Hybrid only | Normal (3 flights) |
| B | Hybrid only | X25519 only | **HelloRetryRequest** (5 flights) |
| C | Hybrid + X25519 | X25519 only | Downgrade to X25519 (3 flights) |

## Key finding (paper §5.4)

**Scenario B (HRR):** One extra round trip — measured as **5 flights instead of 3**.

## Tests

| File | Purpose | Status |
|---|---|:---:|
| `test_negotiation.py` | Verify scenario outcomes | 🔲 |

## Status

🔲 Tests not yet implemented (raw data not yet in measurements/).
