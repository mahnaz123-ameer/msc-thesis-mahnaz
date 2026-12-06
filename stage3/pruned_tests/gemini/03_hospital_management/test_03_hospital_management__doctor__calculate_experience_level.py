import pytest
from doctor import calculate_experience_level


def test_junior_levels():
    assert calculate_experience_level(0) == "Junior"
    assert calculate_experience_level(1) == "Junior"
    assert calculate_experience_level(2) == "Junior"
    assert calculate_experience_level(2.9) == "Junior"


def test_mid_level_boundaries():
    assert calculate_experience_level(3) == "Mid-level"
    assert calculate_experience_level(5) == "Mid-level"
    assert calculate_experience_level(7) == "Mid-level"
    assert calculate_experience_level(7.9) == "Mid-level"


def test_senior_boundaries():
    assert calculate_experience_level(8) == "Senior"
    assert calculate_experience_level(12) == "Senior"
    assert calculate_experience_level(14) == "Senior"
    assert calculate_experience_level(14.9) == "Senior"


def test_expert_boundaries():
    assert calculate_experience_level(15) == "Expert"
    assert calculate_experience_level(25) == "Expert"


def test_negative_experience_returns_none():
    assert calculate_experience_level(-1) is None
    assert calculate_experience_level(-0.1) is None


def test_invalid_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_experience_level("5")
