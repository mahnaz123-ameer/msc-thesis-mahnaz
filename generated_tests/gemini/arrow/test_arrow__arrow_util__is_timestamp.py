import pytest
from arrow.util import is_timestamp


@pytest.mark.parametrize(
    "value",
    [0, 1, -1, 1700000000, 1700000000.123, "1700000000", "1700000000.5", "0", "-42.5"],
)
def test_is_timestamp_valid(value):
    assert is_timestamp(value) is True


@pytest.mark.parametrize(
    "value",
    [True, False, None, [], {}, object(), "abc", "", "12.34.56", b"123"],
)
def test_is_timestamp_invalid(value):
    assert is_timestamp(value) is False


def test_is_timestamp_special_floats():
    assert is_timestamp(float("inf")) is True
    assert is_timestamp("nan") is True
