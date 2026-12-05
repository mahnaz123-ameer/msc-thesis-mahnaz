import pytest
from staff import is_underloaded


def test_below_default_min():
    assert is_underloaded(5) is True


def test_just_below_default_min():
    assert is_underloaded(8) is True


def test_at_default_min_not_underloaded():
    assert is_underloaded(9) is False


def test_above_default_min():
    assert is_underloaded(15) is False


def test_zero_workload_underloaded():
    assert is_underloaded(0) is True


def test_float_just_below_min():
    assert is_underloaded(8.9) is True


def test_custom_min():
    assert is_underloaded(11, min_workload=12) is True
    assert is_underloaded(12, min_workload=12) is False


def test_zero_min_workload():
    assert is_underloaded(0, min_workload=0) is False


@pytest.mark.parametrize("workload, expected", [(8, True), (9, False), (10, False)])
def test_boundaries(workload, expected):
    assert is_underloaded(workload) is expected


def test_none_workload_raises():
    with pytest.raises(TypeError):
        is_underloaded(None)


def test_string_workload_raises():
    with pytest.raises(TypeError):
        is_underloaded("5")
