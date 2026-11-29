"""Deterministic test-data generators.

Every generator accepts an optional ``random.Random`` instance so tests can
pin a seed and reproduce the same values. When no instance is given a
module-level shared generator is used.
"""

from __future__ import annotations

import random
import string
from datetime import date, timedelta
from typing import Optional

from . import validators

_SURNAMES = ("王", "李", "张", "刘", "陈", "杨", "黄", "赵", "吴", "周")
_GIVEN_NAMES = (
    "伟", "芳", "娜", "敏", "静", "磊", "军", "洋", "勇", "艳",
    "杰", "涛", "明", "超", "秀英", "雪", "晨", "子涵", "雨泽", "欣怡",
)

_shared = random.Random()


def _rng(rng: Optional[random.Random]) -> random.Random:
    return rng if rng is not None else _shared


def random_phone(rng: Optional[random.Random] = None) -> str:
    """Generate a syntactically valid mainland China mobile number."""
    r = _rng(rng)
    prefix = r.choice("3456789")
    return "1" + prefix + "".join(r.choice(string.digits) for _ in range(9))


def random_email(rng: Optional[random.Random] = None, domain: str = "example.com") -> str:
    """Generate a lowercase email address on the given domain."""
    r = _rng(rng)
    local = "".join(r.choice(string.ascii_lowercase + string.digits) for _ in range(8))
    return f"{local}@{domain}"


def random_chinese_name(rng: Optional[random.Random] = None) -> str:
    """Combine a built-in surname and given name."""
    r = _rng(rng)
    return r.choice(_SURNAMES) + r.choice(_GIVEN_NAMES)


def random_date(start: date, end: date, rng: Optional[random.Random] = None) -> str:
    """Return a random calendar date between *start* and *end*, inclusive."""
    if end < start:
        raise ValueError("end date must not be earlier than start date")
    r = _rng(rng)
    delta = (end - start).days
    return (start + timedelta(days=r.randint(0, delta))).isoformat()


def generate_record(
    rng: Optional[random.Random] = None,
    *,
    start: Optional[date] = None,
    end: Optional[date] = None,
) -> dict[str, str]:
    """Assemble one composite record with name, phone, email and date."""
    start = start or date(1990, 1, 1)
    end = end or date(2005, 12, 31)
    return {
        "name": random_chinese_name(rng),
        "phone": random_phone(rng),
        "email": random_email(rng),
        "date": random_date(start, end, rng),
    }


__all__ = [
    "random_phone",
    "random_email",
    "random_chinese_name",
    "random_date",
    "generate_record",
    "validators",
]
