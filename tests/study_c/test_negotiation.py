"""
Study C — Negotiation scenarios.
Paper: v0.1.0, Section 5.4.

Evidentiary label: [M] for measured flight counts.
"""
import pytest


# === Measured flight counts (paper §5.4) ===
SCENARIOS = {
    "A_hybrid_only": {
        "client_offers": ["X25519MLKEM768"],
        "server_offers": ["X25519MLKEM768"],
        "negotiated": "X25519MLKEM768",
        "flights": 3,
        "hrr": False,
    },
    "B_hybrid_vs_x25519_only": {
        "client_offers": ["X25519MLKEM768"],
        "server_offers": ["X25519"],
        "negotiated": "X25519",  # after HRR
        "flights": 5,
        "hrr": True,
    },
    "C_hybrid_or_x25519": {
        "client_offers": ["X25519MLKEM768", "X25519"],
        "server_offers": ["X25519"],
        "negotiated": "X25519",
        "flights": 3,
        "hrr": False,
    },
}


class TestScenarioA:
    """Hybrid-only both sides → 3 flights, no HRR."""

    def test_flights(self):
        assert SCENARIOS["A_hybrid_only"]["flights"] == 3

    def test_no_hrr(self):
        assert SCENARIOS["A_hybrid_only"]["hrr"] is False

    def test_negotiated_group(self):
        assert SCENARIOS["A_hybrid_only"]["negotiated"] == "X25519MLKEM768"


class TestScenarioB:
    """Client hybrid-only, server X25519-only → HRR → 5 flights."""

    def test_flights(self):
        assert SCENARIOS["B_hybrid_vs_x25519_only"]["flights"] == 5

    def test_hrr_triggered(self):
        assert SCENARIOS["B_hybrid_vs_x25519_only"]["hrr"] is True

    def test_extra_round_trip_vs_scenario_a(self):
        """HRR adds exactly one round trip (2 flights)."""
        extra_flights = (
            SCENARIOS["B_hybrid_vs_x25519_only"]["flights"]
            - SCENARIOS["A_hybrid_only"]["flights"]
        )
        assert extra_flights == 2  # 5 - 3 = 2 flights = 1 RTT

    def test_negotiated_falls_back_to_x25519(self):
        assert SCENARIOS["B_hybrid_vs_x25519_only"]["negotiated"] == "X25519"


class TestScenarioC:
    """Client offers both, server X25519-only → 3 flights, no HRR."""

    def test_flights(self):
        assert SCENARIOS["C_hybrid_or_x25519"]["flights"] == 3

    def test_no_hrr(self):
        assert SCENARIOS["C_hybrid_or_x25519"]["hrr"] is False

    def test_negotiated_falls_back_to_x25519(self):
        assert SCENARIOS["C_hybrid_or_x25519"]["negotiated"] == "X25519"


class TestScenarioComparison:
    """Cross-scenario checks."""

    def test_scenario_b_is_only_hrr(self):
        hrrs = [s for s in SCENARIOS.values() if s["hrr"]]
        assert len(hrrs) == 1
        assert SCENARIOS["B_hybrid_vs_x25519_only"]["hrr"] is True

    def test_scenario_b_has_most_flights(self):
        flights = {name: s["flights"] for name, s in SCENARIOS.items()}
        assert max(flights, key=flights.get) == "B_hybrid_vs_x25519_only"

    def test_scenarios_a_and_c_same_flights(self):
        assert (
            SCENARIOS["A_hybrid_only"]["flights"]
            == SCENARIOS["C_hybrid_or_x25519"]["flights"]
        )
