# Tests

Validation tests for the four studies in paper v0.1.0, Section 5.

## Structure

| Directory | Study | Paper section | Status |
|---|---|---|:---:|
| `study_a/` | ML-KEM primitive costs | §5.3 | 🔲 |
| `study_b/` | 30,000 TLS 1.3 handshakes | §5.4 | 🔲 |
| `study_c/` | Negotiation scenarios | §5.4 | 🔲 |
| `study_d/` | Wire-size + TCP-flight model | §5.5 | 🔲 |
| `fixtures/` | Shared test data | — | 🔲 |

## Evidentiary labels

All expected values in tests carry one of:
- **[M]** — Measured (from paper)
- **[A]** — Analytical (computed)
- **[I]** — Illustrative (assumed)
- **[C]** — Cited (from literature)

## Running tests

```bash
# All tests
pytest tests/ -v

# Per study
pytest tests/study_a/ -v
pytest tests/study_b/ -v
pytest tests/study_c/ -v
pytest tests/study_d/ -v
```

Status

🔲 Not yet populated — planned tests defined in each subdirectory README.
