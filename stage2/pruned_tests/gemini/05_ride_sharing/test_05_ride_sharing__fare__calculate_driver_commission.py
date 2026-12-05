import pytest
from fare import calculate_driver_commission


def test_calculate_driver_commission_default():
    assert calculate_driver_commission(100) == 80.0
    assert calculate_driver_commission(123.45) == 98.76


def test_calculate_driver_commission_custom_percent():
    assert calculate_driver_commission(200, 75) == 150.0
    assert calculate_driver_commission(100, 100) == 100.0


@pytest.mark.parametrize("fare,pct", [
    (0, 80),
    (-50, 80),
    (100, 0),
    (100, -10),
    (0, 0),
])
def test_calculate_driver_commission_non_positive_inputs(fare, pct):
    assert calculate_driver_commission(fare, pct) is None


def test_calculate_driver_commission_invalid_type_raises():
    with pytest.raises(TypeError):
        calculate_driver_commission(None)
