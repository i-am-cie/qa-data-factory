"""Deterministic masking helpers for privacy-safe test data."""

from __future__ import annotations


def _mask_edges(value: str, head: int, tail: int, mask_char: str = "*") -> str:
    if len(value) <= head + tail:
        return mask_char * len(value)
    body = mask_char * (len(value) - head - tail)
    return value[:head] + body + value[-tail:]


def mask_phone(value: str) -> str:
    """Mask a mainland China mobile number as ``138****1234``."""
    if not isinstance(value, str) or not value:
        return ""
    if len(value) == 11:
        return _mask_edges(value, 3, 4)
    return _mask_edges(value, 1, 1)


def mask_email(value: str) -> str:
    """Keep the first local-part character and the domain; mask the rest."""
    if not isinstance(value, str) or "@" not in value:
        return ""
    local, domain = value.split("@", 1)
    if len(local) <= 1:
        masked_local = "*"
    else:
        masked_local = local[0] + "*" * (len(local) - 1)
    return f"{masked_local}@{domain}"


def mask_id_card(value: str) -> str:
    """Mask an 18-digit ID card, keeping the first 6 and last 4 characters."""
    if not isinstance(value, str) or not value:
        return ""
    if len(value) == 18:
        return _mask_edges(value, 6, 4)
    return _mask_edges(value, 1, 1)


__all__ = ["mask_phone", "mask_email", "mask_id_card"]
