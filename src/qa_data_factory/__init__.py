"""qa-data-factory: deterministic test-data helpers for QA work.

Pure Python standard library only. Includes format validators, random
generators with seedable reproducibility, boundary-value analysis and
privacy masking.
"""

from . import boundaries, generators, masking, validators

__version__ = "0.1.0"

__all__ = ["boundaries", "generators", "masking", "validators", "__version__"]
