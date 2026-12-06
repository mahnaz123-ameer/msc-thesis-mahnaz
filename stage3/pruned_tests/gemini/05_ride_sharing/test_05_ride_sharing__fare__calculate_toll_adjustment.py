import pytest
from fare import calculate_toll_adjustment


def test_calculate_toll_adjustment_normal():
    assert calculate_toll_adjustment(120, 30) == 150
    assert calculate_toll_adjustment(99.555, 10.111) == 109.67


def test_calculate_toll_adjustment_zeros():
    assert calculate_toll_adjustment(0, 0) == 0
    assert calculate_toll_adjustment(100, 0) == 100
    assert calculate_toll_adjustment(0, 25) == 25


@pytest.mark.parametrize("base,toll", [
    (-1, 10),
    (100, -5),
    (-10, -10),
])
def test_calculate_toll_adjustment_negative_inputs(base, toll):
    assert calculate_toll_adjustment(base, toll) is None


def test_calculate_toll_adjustment_invalid_type_raises():
    with pytest.raises(TypeError):
        calculate_toll_adjustment(None, 10)
