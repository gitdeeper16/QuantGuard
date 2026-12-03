"""
Study B — Full TLS 1.3 handshake CPU.
Paper: v0.1.0, Section 5.4, Table 4, Figure 6.

Evidentiary label: [M] for measured values.
"""
import pytest


# === Measured values from paper (Table 4) ===
HANDSHAKE_CPU = {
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
}

# Hybrid vs X25519 delta (paper §5.4)
HYBRID_DELTA = {
    "median_total_us": 72,
    "bootstrap_ci_low_us": 71,
    "bootstrap_ci_high_us": 74,
    "server_share_us": 44,
    "client_share_us": 29,
    "relative_percent": 12,
    "prob_random_hybrid_gt_random_x25519": 0.71,
}


class TestTable4Consistency:
    """Verify Table 4 internal consistency (total = client + server)."""

    @pytest.mark.parametrize("group", ["X25519", "ML-KEM-768", "X25519MLKEM768"])
    def test_total_equals_client_plus_server(self, group):
        v = HANDSHAKE_CPU[group]
        assert abs(v["total_median_us"] - (v["client_median_us"] + v["server_median_us"])) <= 1, (
            f"{group}: total ({v['total_median_us']}) != "
            f"client ({v['client_median_us']}) + server ({v['server_median_us']})"
        )

    @pytest.mark.parametrize("group", ["X25519", "ML-KEM-768", "X25519MLKEM768"])
    def test_p5_less_than_p95(self, group):
        v = HANDSHAKE_CPU[group]
        assert v["total_p5_us"] < v["total_p95_us"]

    @pytest.mark.parametrize("group", ["X25519", "ML-KEM-768", "X25519MLKEM768"])
    def test_median_within_p5_p95(self, group):
        v = HANDSHAKE_CPU[group]
        assert v["total_p5_us"] <= v["total_median_us"] <= v["total_p95_us"]

    @pytest.mark.parametrize("group", ["X25519", "ML-KEM-768", "X25519MLKEM768"])
    def test_three_round_medians(self, group):
        v = HANDSHAKE_CPU[group]
        assert len(v["per_round_medians_us"]) == 3


class TestMedianOrdering:
    """Verify ML-KEM is cheapest, hybrid most expensive (paper Figure 6)."""

    def test_total_median_ordering(self):
        ml = HANDSHAKE_CPU["ML-KEM-768"]["total_median_us"]
        x = HANDSHAKE_CPU["X25519"]["total_median_us"]
        hyb = HANDSHAKE_CPU["X25519MLKEM768"]["total_median_us"]
        assert ml < x < hyb, f"Expected ML ({ml}) < X ({x}) < Hybrid ({hyb})"


class TestHybridDelta:
    """Verify hybrid vs X25519 delta (paper §5.4)."""

    def test_delta_median(self):
        computed = (
            HANDSHAKE_CPU["X25519MLKEM768"]["total_median_us"]
            - HANDSHAKE_CPU["X25519"]["total_median_us"]
        )
        assert computed == HYBRID_DELTA["median_total_us"]

    def test_bootstrap_ci_brackets_median(self):
        assert (
            HYBRID_DELTA["bootstrap_ci_low_us"]
            <= HYBRID_DELTA["median_total_us"]
            <= HYBRID_DELTA["bootstrap_ci_high_us"]
        )

    def test_ci_width(self):
        width = (
            HYBRID_DELTA["bootstrap_ci_high_us"]
            - HYBRID_DELTA["bootstrap_ci_low_us"]
        )
        assert width == 3  # 71 to 74 inclusive = 3 µs

    def test_client_plus_server_share_equals_median(self):
        total = HYBRID_DELTA["client_share_us"] + HYBRID_DELTA["server_share_us"]
        assert abs(total - HYBRID_DELTA["median_total_us"]) <= 1

    def test_relative_percent(self):
        computed = round(
            100 * HYBRID_DELTA["median_total_us"]
            / HANDSHAKE_CPU["X25519"]["total_median_us"]
        )
        assert computed == HYBRID_DELTA["relative_percent"]
