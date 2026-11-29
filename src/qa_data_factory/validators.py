"""Format validators for common Chinese test data.

All validators return ``True`` only for a well-formed value. They do not
check whether the phone number, email or ID card actually belongs to a
real person.
"""

from __future__ import annotations

import re
from datetime import datetime

_PHONE_RE = re.compile(r"^1[3-9]\d{9}$")
_EMAIL_RE = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$"
)
_ID_WEIGHTS = (7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
_ID_CHECK_CODES = ("1", "0", "X", "9", "8", "7", "6", "5", "4", "3")


def is_valid_phone(value: str) -> bool:
    """Return ``True`` for an 11-digit mainland China mobile number."""
    if not isinstance(value, str):
        return False
    return bool(_PHONE_RE.match(value))


def is_valid_email(value: str) -> bool:
    """Return ``True`` for a syntactically valid email address."""
    if not isinstance(value, str):
        return False
    if len(value) > 254:
        return False
    return bool(_EMAIL_RE.match(value))


def compute_id_check_code(first_seventeen: str) -> str:
    """Compute the 18th check code for a 17-digit ID card prefix."""
    total = sum(int(digit) * weight for digit, weight in zip(first_seventeen, _ID_WEIGHTS))
    return _ID_CHECK_CODES[total % 11]


def is_valid_id_card(value: str) -> bool:
    """Return ``True`` for a 18-digit mainland China ID card with a valid check code."""
    if not isinstance(value, str):
        return False
    if len(value) != 18:
        return False
    body, check = value[:17], value[17].upper()
    if not body.isdigit():
        return False
    if check not in "0123456789X":
        return False
    return compute_id_check_code(body) == check


def is_valid_date(value: str, fmt: str = "%Y-%m-%d") -> bool:
    """Return ``True`` if *value* parses as a real calendar date."""
    if not isinstance(value, str):
        return False
    try:
        datetime.strptime(value, fmt)
    except ValueError:
        return False
    return True
