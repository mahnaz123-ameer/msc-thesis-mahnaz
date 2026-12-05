import pytest
from doctor import calculate_experience_level


@pytest.mark.parametrize("years, level", [
    (0, "Junior"), (1, "Junior"), (2, "Junior"), (2.99, "Junior"),
    (3, "Mid-level"), (5, "Mid-level"), (7, "Mid-level"), (7.9, "Mid-level"),
    (8, "Senior"), (10, "Senior"), (14, "Senior"),
    (15, "Expert"), (30, "Expert"), (100, "Expert"),
])
def test_experience_levels(years, level):
    assert calculate_experience_level(years) == level


def test_negative_returns_none():
    assert calculate_experience_level(-1) is None


def test_small_negative_float_returns_none():
    assert calculate_experience_level(-0.01) is None


def test_string_raises_type_error():
    with pytest.raises(TypeError):
        calculate_experience_level("5")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        calculate_experience_level(None)
