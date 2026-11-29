import pytest

from qa_data_factory import masking, validators


def test_mask_phone_keeps_head_and_tail():
    assert masking.mask_phone("13812345678") == "138****5678"


def test_mask_email_keeps_first_local_char_and_domain():
    assert masking.mask_email("alice@example.com") == "a****@example.com"


def test_mask_id_card_keeps_head_six_and_tail_four():
    prefix = "11010119900307775"
    id_card = prefix + validators.compute_id_check_code(prefix)
    masked = masking.mask_id_card(id_card)
    assert masked[:6] == "110101"
    assert masked[-4:] == id_card[-4:]
    assert "*" in masked


@pytest.mark.parametrize("value", ["", None, 12345])
def test_mask_phone_handles_empty_or_invalid(value):
    assert masking.mask_phone(value) == ""


def test_mask_email_without_at_returns_empty():
    assert masking.mask_email("aliceexample.com") == ""
