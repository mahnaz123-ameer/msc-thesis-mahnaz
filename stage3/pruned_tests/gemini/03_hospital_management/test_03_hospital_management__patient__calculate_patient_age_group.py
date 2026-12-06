import pytest
from patient import calculate_patient_age_group


def test_age_group_normal_categories():
    assert calculate_patient_age_group(1) == "Infant"
    assert calculate_patient_age_group(8) == "Child"
    assert calculate_patient_age_group(15) == "Adolescent"
    assert calculate_patient_age_group(35) == "Adult"
    assert calculate_patient_age_group(70) == "Senior"


@pytest.mark.parametrize(
    "age,expected",
    [
        (0, "Infant"),
        (1.9, "Infant"),
        (2, "Child"),
        (12, "Child"),
        (12.9, "Child"),
        (13, "Adolescent"),
        (17, "Adolescent"),
        (17.9, "Adolescent"),
        (18, "Adult"),
        (59, "Adult"),
        (59.9, "Adult"),
        (60, "Senior"),
        (120, "Senior"),
    ],
)
def test_age_group_boundaries(age, expected):
    assert calculate_patient_age_group(age) == expected


def test_age_group_negative_ages():
    assert calculate_patient_age_group(-1) is None
    assert calculate_patient_age_group(-0.1) is None
    assert calculate_patient_age_group(-100) is None


def test_age_group_invalid_type():
    with pytest.raises(TypeError):
        calculate_patient_age_group("25")
    with pytest.raises(TypeError):
        calculate_patient_age_group(None)
