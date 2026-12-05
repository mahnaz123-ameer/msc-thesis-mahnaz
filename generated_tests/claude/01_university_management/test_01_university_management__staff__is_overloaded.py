import pytest
from staff import is_overloaded


def test_below_default_max():
    assert is_overloaded(12) is False


def test_at_default_max_not_overloaded():
    assert is_overloaded(18) is False


def test_just_above_default_max():
    assert is_overloaded(19) is True


def test_float_just_above_max():
    assert is_overloaded(18.5) is True


def test_zero_workload():
    assert is_overloaded(0) is False


def test_custom_max_exceeded():
    assert is_overloaded(13, max_workload=12) is True


def test_custom_max_equal():
    assert is_overloaded(12, max_workload=12) is False


@pytest.mark.parametrize("workload, expected", [(17, False), (18, False), (19, True)])
def test_boundaries(workload, expected):
    assert is_overloaded(workload) is expected


def test_negative_workload():
    assert is_overloaded(-1) is False


def test_none_workload_raises():
    with pytest.raises(TypeError):
        is_overloaded(None)


def test_string_workload_raises():
    with pytest.raises(TypeError):
        is_overloaded("20")
