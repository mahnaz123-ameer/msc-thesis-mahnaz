import pytest
from interest import get_fd_rate_by_tenure


@pytest.mark.parametrize("months, rate", [
    (4, 5.5),
    (9, 6.0),
    (18, 6.5),
    (30, 7.0),
    (60, 7.5),
])
def test_typical_tenures(months, rate):
    assert get_fd_rate_by_tenure(months) == rate


@pytest.mark.parametrize("months, rate", [
    (3, 5.5),
    (5, 5.5),
    (6, 6.0),
    (11, 6.0),
    (12, 6.5),
    (23, 6.5),
    (24, 7.0),
    (35, 7.0),
    (36, 7.5),
])
def test_boundaries(months, rate):
    assert get_fd_rate_by_tenure(months) == rate


def test_fractional_boundaries():
    assert get_fd_rate_by_tenure(2.99) is None
    assert get_fd_rate_by_tenure(5.99) == 5.5
    assert get_fd_rate_by_tenure(11.5) == 6.0


def test_below_minimum_returns_none():
    assert get_fd_rate_by_tenure(2) is None


def test_zero_returns_none():
    assert get_fd_rate_by_tenure(0) is None


def test_negative_returns_none():
    assert get_fd_rate_by_tenure(-12) is None


def test_very_long_tenure():
    assert get_fd_rate_by_tenure(1200) == 7.5


def test_none_raises():
    with pytest.raises(TypeError):
        get_fd_rate_by_tenure(None)


def test_string_raises():
    with pytest.raises(TypeError):
        get_fd_rate_by_tenure("12")
