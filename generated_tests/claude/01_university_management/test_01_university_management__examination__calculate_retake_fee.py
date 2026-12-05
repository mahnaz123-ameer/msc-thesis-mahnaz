import pytest
from examination import calculate_retake_fee


def test_first_retake_equals_original_fee():
    assert calculate_retake_fee(1000, 1) == 1000


def test_second_retake_doubles_fee():
    assert calculate_retake_fee(1000, 2) == 2000


def test_third_retake_triples_fee():
    assert calculate_retake_fee(1500, 3) == 4500


def test_float_original_fee():
    assert calculate_retake_fee(99.5, 2) == pytest.approx(199.0)


def test_zero_original_fee():
    assert calculate_retake_fee(0, 3) == 0


def test_large_retake_number():
    assert calculate_retake_fee(500, 100) == 50000


def test_zero_retake_number_returns_none():
    assert calculate_retake_fee(1000, 0) is None


def test_negative_retake_number_returns_none():
    assert calculate_retake_fee(1000, -1) is None


@pytest.mark.parametrize("retake", [0, -1, -10])
def test_non_positive_retake_numbers_return_none(retake):
    assert calculate_retake_fee(500, retake) is None


def test_negative_original_fee_is_multiplied():
    assert calculate_retake_fee(-100, 2) == -200


def test_none_retake_number_raises():
    with pytest.raises(TypeError):
        calculate_retake_fee(1000, None)


def test_string_retake_number_raises():
    with pytest.raises(TypeError):
        calculate_retake_fee(1000, "2")
