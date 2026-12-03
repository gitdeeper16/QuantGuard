"""
Pytest configuration for QuantGuard tests.
"""
import sys
from pathlib import Path

# Add fixtures to path
sys.path.insert(0, str(Path(__file__).parent / "fixtures"))


def pytest_configure(config):
    """Register custom markers."""
    config.addinivalue_line(
        "markers", "measured: [M] tests derived from measured values"
    )
    config.addinivalue_line(
        "markers", "analytical: [A] tests derived from analytical computations"
    )
    config.addinivalue_line(
        "markers", "cited: [C] tests derived from cited constants"
    )
