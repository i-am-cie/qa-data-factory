import pytest

from qa_data_factory import validators


def test_phone_accepts_valid_mobile():
    assert validators.is_valid_phone("13812345678") is True


@pytest.mark.parametrize(
    "value",
    [
        "23812345678",  # second digit not in 3-9
        "1381234567",  # 10 digits
        "138123456789",  # 12 digits
        "1381234567a",  # contains a letter
        "",
        None,
        13812345678,
    ],
)
def test_phone_rejects_invalid(value):
    assert validators.is_valid_phone(value) is False


def test_email_accepts_valid_address():
    assert validators.is_valid_email("alice@example.com") is True


@pytest.mark.parametrize(
    "value",
    ["alice@example", "alice@.com", "@example.com", "al ice@example.com", "", None],
)
def test_email_rejects_invalid(value):
    assert validators.is_valid_email(value) is False


def _make_id_card(prefix17: str) -> str:
    return prefix17 + validators.compute_id_check_code(prefix17)


def test_id_card_accepts_valid_check_code():
    id_card = _make_id_card("11010119900307775")
    assert validators.is_valid_id_card(id_card) is True


def test_id_card_rejects_wrong_check_code():
    id_card = _make_id_card("11010119900307775")
    wrong = id_card[:-1] + ("0" if id_card[-1] != "0" else "1")
    assert validators.is_valid_id_card(wrong) is False


@pytest.mark.parametrize("value", ["1101011990030777", "110101199003077750", "1101011990030777x", None])
def test_id_card_rejects_malformed(value):
    assert validators.is_valid_id_card(value) is False


def test_date_accepts_real_calendar_date():
    assert validators.is_valid_date("2024-02-29") is True  # leap year


@pytest.mark.parametrize("value", ["2026-02-29", "2026-13-01", "2026-02-30", "not-a-date", None])
def test_date_rejects_impossible_date(value):
    assert validators.is_valid_date(value) is False
