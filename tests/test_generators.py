import random
from datetime import date

import pytest

from qa_data_factory import generators, validators


def test_generators_are_reproducible_with_same_seed():
    a = random.Random(42)
    b = random.Random(42)
    assert generators.generate_record(a) == generators.generate_record(b)


def test_generated_record_passes_validators():
    rng = random.Random(7)
    record = generators.generate_record(rng)
    assert validators.is_valid_phone(record["phone"])
    assert validators.is_valid_email(record["email"])
    assert validators.is_valid_date(record["date"])
    assert 2 <= len(record["name"]) <= 4


def test_random_date_stays_in_range():
    rng = random.Random(1)
    start, end = date(2020, 1, 1), date(2020, 1, 31)
    for _ in range(20):
        day = generators.random_date(start, end, rng)
        assert "2020-01-" in day


def test_random_date_rejects_inverted_range():
    with pytest.raises(ValueError):
        generators.random_date(date(2020, 1, 2), date(2020, 1, 1))


def test_random_email_uses_custom_domain():
    rng = random.Random(3)
    assert generators.random_email(rng, domain="qa.local").endswith("@qa.local")
