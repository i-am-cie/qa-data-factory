import pytest

from qa_data_factory import boundaries


def test_numeric_boundary_cases_values_and_kinds():
    cases = boundaries.numeric_boundary_cases(1, 10)
    assert [c["value"] for c in cases] == [0, 1, 10, 11]
    assert [c["kind"] for c in cases] == [
        "invalid_below_min",
        "valid_min",
        "valid_max",
        "invalid_above_max",
    ]


def test_partition_range_describes_classes():
    partition = boundaries.partition_range(5, 20)
    assert partition["valid"]["range"] == [5, 20]
    assert partition["invalid"][0]["range"] == [None, 4]
    assert partition["invalid"][1]["range"] == [21, None]
    assert None in partition["empty"] and "" in partition["empty"]


def test_length_boundary_cases():
    cases = boundaries.length_boundary_cases(8)
    assert [c["length"] for c in cases] == [0, 1, 8, 9]


def test_numeric_boundary_rejects_inverted_range():
    with pytest.raises(ValueError):
        boundaries.numeric_boundary_cases(10, 1)


def test_length_boundary_rejects_negative():
    with pytest.raises(ValueError):
        boundaries.length_boundary_cases(-1)


@pytest.mark.parametrize("value", ["", None, "   ", "\t"])
def test_is_empty_truthy_for_blank(value):
    assert boundaries.is_empty(value) is True


@pytest.mark.parametrize("value", ["a", "  x  ", 0, False])
def test_is_empty_falsy_for_non_blank(value):
    assert boundaries.is_empty(value) is False
