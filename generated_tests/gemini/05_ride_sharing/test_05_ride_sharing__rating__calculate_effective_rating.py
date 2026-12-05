import pytest
from rating import calculate_effective_rating


def test_calculate_effective_rating_normal():
    assert calculate_effective_rating(4.8, 3) == 4.5
    assert calculate_effective_rating(5.0, 0) == 5.0


def test_calculate_effective_rating_clamped_at_one():
    assert calculate_effective_rating(2.0, 50) == 1.0
    assert calculate_effective_rating(1.0, 0) == 1.0


@pytest.mark.parametrize("raw", [0.99, 0, -2, 5.01, 6])
def test_calculate_effective_rating_out_of_range(raw):
    assert calculate_effective_rating(raw, 2) is None


def test_calculate_effective_rating_invalid_type_raises():
    with pytest.raises(TypeError):
        calculate_effective_rating(None, 2)
