"""
QuantGuard — A Measurement-Driven Research Framework for
Post-Quantum Cryptographic Transition.

Version: 0.1.0
Author: Samir Baladi (ORCID 0009-0003-8903-0029)
License: CC-BY-4.0
DOI: 10.5281/zenodo.24766430
OSF: 10.17605/OSF.IO/W4S7Y
Figshare: 10.6084/m9.figshare.35203780
"""

__version__ = "0.1.0"
__author__ = "Samir Baladi"
__orcid__ = "0009-0003-8903-0029"
__license__ = "CC-BY-4.0"

__all__ = [
    "analyze_study_b",
    "model_study_d",
    "mosca_margin",
    "capacity_planning",
    "wire_size_analysis",
]

# Submodule access (lazy imports to avoid heavy dependencies on import)
from . import analyze_study_b
from . import model_study_d
from . import mosca_margin
from . import capacity_planning
from . import wire_size_analysis
