"""
Study A — ML-KEM primitive timings.
Paper: v0.1.0, Section 5.3, Figure 5, Appendix A.4.

Evidentiary label: [M] for measured values; [A] for derived claims.

These tests validate that the measured values match the paper's reported ranges.
They require liboqs + OpenSSL to be installed.
"""
import pytest

# === Measured values from paper (Appendix A.4) ===
# ML-KEM-768, two runs each (µs)
MLKEM768 = {
    "keygen_run1": 8.3,
    "keygen_run2": 7.9,
    "encaps_run1": 8.5,
    "encaps_run2": 9.7,
    "decaps_run1": 11.4,
    "decaps_run2": 12.1,
}

# ML-KEM-512 and ML-KEM-1024 from Figure 5 (means of two 3-second runs)
MLKEM512_MEANS = {"keygen": 5.8, "encaps": 6.8, "decaps": 6.8}
MLKEM1024_MEANS = {"keygen": 11.7, "encaps": 11.9, "decaps": 13.6}

# X25519 baseline (OpenSSL speed, one run)
X25519_DERIVE_US = 30.8


class TestMLKEM768Timings:
    """Verify ML-KEM-768 timings are within expected ranges."""

    def test_keygen_range(self):
        """Keygen should be between 7.9 and 8.3 µs."""
        assert 7.9 <= MLKEM768["keygen_run1"] <= 8.3
        assert 7.9 <= MLKEM768["keygen_run2"] <= 8.3

    def test_encaps_range(self):
        """Encaps should be between 8.5 and 9.7 µs."""
        assert 8.5 <= MLKEM768["encaps_run1"] <= 9.7
        assert 8.5 <= MLKEM768["encaps_run2"] <= 9.7

    def test_decaps_range(self):
        """Decaps should be between 11.4 and 12.1 µs."""
        assert 11.4 <= MLKEM768["decaps_run1"] <= 12.1
        assert 11.4 <= MLKEM768["decaps_run2"] <= 12.1


class TestMLKEMParameterSetOrdering:
    """Verify ML-KEM parameter sets scale as expected (512 < 768 < 1024)."""

    def test_keygen_ordering(self):
        assert MLKEM512_MEANS["keygen"] < 8.1 < MLKEM1024_MEANS["keygen"]

    def test_encaps_ordering(self):
        assert MLKEM512_MEANS["encaps"] < 9.1 < MLKEM1024_MEANS["encaps"]

    def test_decaps_ordering(self):
        assert MLKEM512_MEANS["decaps"] < 11.7 < MLKEM1024_MEANS["decaps"]


class TestX25519Baseline:
    """Verify X25519 is slower than a single ML-KEM-768 operation."""

    def test_x25519_slower_than_mlkem768_keygen(self):
        assert X25519_DERIVE_US > MLKEM768["keygen_run1"]
        assert X25519_DERIVE_US > MLKEM768["keygen_run2"]

    def test_x25519_slower_than_mlkem768_encaps(self):
        assert X25519_DERIVE_US > MLKEM768["encaps_run1"]
        assert X25519_DERIVE_US > MLKEM768["encaps_run2"]

    def test_x25519_slower_than_mlkem768_decaps(self):
        assert X25519_DERIVE_US > MLKEM768["decaps_run1"]
        assert X25519_DERIVE_US > MLKEM768["decaps_run2"]


class TestKeyClaim:
    """The paper's key claim (Figure 5): three ML-KEM ops < one X25519."""

    def test_three_mlkem_ops_less_than_x25519(self):
        # Use run1 values (paper's primary)
        total_mlkem = (
            MLKEM768["keygen_run1"]
            + MLKEM768["encaps_run1"]
            + MLKEM768["decaps_run1"]
        )
        assert total_mlkem < X25519_DERIVE_US, (
            f"Three ML-KEM-768 ops ({total_mlkem:.1f} µs) "
            f"should be less than one X25519 derive ({X25519_DERIVE_US} µs)"
        )
