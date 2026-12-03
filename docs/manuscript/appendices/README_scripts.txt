QuantGuard v0.1.0 — measurement artifacts (supports Appendix A of the paper)
Project DOI: https://doi.org/10.5281/zenodo.24766430   Author: Samir Baladi (ORCID 0009-0003-8903-0029)

hs.c / hs2.c   in-memory TLS 1.3 handshake harness (C, OpenSSL 3.0.13 + oqs-provider). hs2 adds a separate server group list.
analyze.py     Study B statistics (medians, percentile bootstrap, Mann-Whitney) -> results.json
model.py       Study D flight-size accounting, latency model, QKD thresholds -> model.json
figs_qg.py     figure generation
res/           per-handshake CPU records (client_us,server_us,wall_us) and run summaries; liboqs speed output
Test certificate: openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout k.pem -out c.pem -subj /CN=localhost
Versions: liboqs 0.18.0-dev (43f2367), oqs-provider bad5f86. Environment: 2-vCPU KVM VM, Xeon 2.10 GHz. No licence has been assigned (open item TBD-4).
