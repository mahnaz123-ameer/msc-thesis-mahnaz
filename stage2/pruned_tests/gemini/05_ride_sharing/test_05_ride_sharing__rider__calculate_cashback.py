import pytest
from rider import calculate_cashback


def test_calculate_cashback_normal_and_capped():
    assert calculate_cashback(200, 10) == 20.0
    assert calculate_cashback(1000, 10) == 50
    assert calculate_cashback(1000, 10, max_cashback=80) == 80


def test_calculate_cashback_rounding():
    assert calculate_cashback(123.45, 7) == 8.64


@pytest.mark.parametrize("fare,pct", [(0, 10), (-50, 10), (100, 0), (100, -5)])
def test_calculate_cashback_non_positive_inputs(fare, pct):
    assert calculate_cashback(fare, pct) == 0


def test_calculate_cashback_invalid_type_raises():
    with pytest.raises(TypeError):
        calculate_cashback(None, 10)
