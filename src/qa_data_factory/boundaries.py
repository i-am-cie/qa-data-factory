"""Boundary-value and equivalence-class helpers for test design.

The helpers are pure and deterministic: they describe the input domain,
they do not call any model or external service.
"""

from __future__ import annotations

from typing import Any, Optional

# Values that represent "no input" in many form fields.
EMPTY_VALUES: tuple[Any, ...] = ("", None)


def is_empty(value: Any) -> bool:
    """Return ``True`` for ``None`` or a whitespace-only string."""
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip() == ""
    return False


def numeric_boundary_cases(low: int, high: int) -> list[dict[str, Any]]:
    """Build boundary cases for a closed numeric range ``[low, high]``.

    Returns one case per edge: just below the minimum, the minimum, the
    maximum, and just above the maximum. Each case carries a ``kind`` label
    that marks whether it belongs to the valid equivalence class.
    """
    if high < low:
        raise ValueError("high must be greater than or equal to low")
    return [
        {"value": low - 1, "kind": "invalid_below_min"},
        {"value": low, "kind": "valid_min"},
        {"value": high, "kind": "valid_max"},
        {"value": high + 1, "kind": "invalid_above_max"},
    ]


def partition_range(low: int, high: int) -> dict[str, Any]:
    """Describe the valid and invalid equivalence classes of a range."""
    if high < low:
        raise ValueError("high must be greater than or equal to low")
    return {
        "valid": {"range": [low, high], "description": f"values between {low} and {high}, inclusive"},
        "invalid": [
            {"range": [None, low - 1], "description": "values below the minimum"},
            {"range": [high + 1, None], "description": "values above the maximum"},
        ],
        "empty": list(EMPTY_VALUES),
    }


def length_boundary_cases(max_length: int) -> list[dict[str, Any]]:
    """Boundary lengths for a string field capped at *max_length*."""
    if max_length < 0:
        raise ValueError("max_length must not be negative")
    return [
        {"length": 0, "kind": "empty"},
        {"length": 1, "kind": "min_non_empty"},
        {"length": max_length, "kind": "valid_max"},
        {"length": max_length + 1, "kind": "invalid_overflow"},
    ]


__all__ = [
    "EMPTY_VALUES",
    "is_empty",
    "numeric_boundary_cases",
    "partition_range",
    "length_boundary_cases",
]
