"""
All measured values from paper v0.1.0.

Evidentiary labels:
- [M] measured
- [A] analytical
- [I] illustrative
- [C] cited
"""

# === Study A: ML-KEM-768 primitives (§5.3, App. A.4) — [M] ===
STUDY_A = {
    "mlkem768": {
        "keygen_run1_us": 8.3,
        "keygen_run2_us": 7.9,
        "encaps_run1_us": 8.5,
        "encaps_run2_us": 9.7,
        "decaps_run1_us": 11.4,
        "decaps_run2_us": 12.1,
    },
    "x25519_derive_us": 30.8,
}

# === Study B: Handshake CPU (§5.4, Table 4) — [M] ===
STUDY_B = {
    "X25519": {
        "client_median_us": 396,
        "server_median_us": 202,
        "total_median_us": 598,
        "total_p5_us": 476,
        "total_p95_us": 984,
        "per_round_medians_us": [636, 589, 590],
    },
    "ML-KEM-768": {
        "client_median_us": 340,
        "server_median_us": 136,
        "total_median_us": 477,
        "total_p5_us": 415,
        "total_p95_us": 768,
        "per_round_medians_us": [470, 482, 481],
    },
    "X25519MLKEM768": {
        "client_median_us": 425,
        "server_median_us": 246,
        "total_median_us": 670,
        "total_p5_us": 575,
        "total_p95_us": 1134,
        "per_round_medians_us": [666, 671, 683],
    },
    "hybrid_delta": {
        "median_total_us": 72,
        "bootstrap_ci_low_us": 71,
        "bootstrap_ci_high_us": 74,
        "server_share_us": 44,
        "client_share_us": 29,
        "relative_percent": 12,
        "prob_random_hybrid_gt_random_x25519": 0.71,
    },
}

# === Study C: Negotiation (§5.4) — [M] ===
STUDY_C = {
    "scenario_a_hybrid_only": {"flights": 3, "hrr": False},
    "scenario_b_hybrid_vs_x25519": {"flights": 5, "hrr": True},
    "scenario_c_hybrid_or_x25519": {"flights": 3, "hrr": False},
}

# === Study D: Wire size (§5.5) — [M] + [A] ===
STUDY_D = {
    "measured_client_flight_b": 1379,
    "measured_server_flight_b": 1845,
    "computed_mldsa65_two_cert_server_flight_kb": 15.7,
    "tcp_initial_window_b": 14500,
}
