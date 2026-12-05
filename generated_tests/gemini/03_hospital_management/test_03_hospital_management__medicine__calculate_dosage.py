import pytest
from medicine import calculate_dosage


def test_calculate_dosage_exact():
    assert calculate_dosage(70, 10, 2) == 350.0


def test_calculate_dosage_rounding():
    assert calculate_dosage(70, 10, 3) == 233.33


def test_calculate_dosage_single_daily_dose():
    assert calculate_dosage(55.5, 2, 1) == 111.0


def test_calculate_dosage_fractional_inputs():
    assert calculate_dosage(12.5, 1.5, 4) == 4.69


@pytest.mark.parametrize(
    "weight,dose,freq",
    [
        (0, 10, 2),
        (-5, 10, 2),
        (70, 0, 2),
        (70, -1, 2),
        (70, 10, 0),
        (70, 10, -3),
    ],
)
def test_calculate_dosage_non_positive_inputs(weight, dose, freq):
    assert calculate_dosage(weight, dose, freq) is None
