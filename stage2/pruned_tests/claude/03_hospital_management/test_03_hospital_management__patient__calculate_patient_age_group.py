import pytest
from patient import calculate_patient_age_group


@pytest.mark.parametrize("age", [0, 1, 1.9])
def test_infant(age):
    assert calculate_patient_age_group(age) == "Infant"


@pytest.mark.parametrize("age", [2, 7, 12])
def test_child(age):
    assert calculate_patient_age_group(age) == "Child"


@pytest.mark.parametrize("age", [13, 15, 17])
def test_adolescent(age):
    assert calculate_patient_age_group(age) == "Adolescent"


@pytest.mark.parametrize("age", [18, 35, 59])
def test_adult(age):
    assert calculate_patient_age_group(age) == "Adult"


@pytest.mark.parametrize("age", [60, 85, 120])
def test_senior(age):
    assert calculate_patient_age_group(age) == "Senior"


def test_boundary_12_point_9_is_child():
    assert calculate_patient_age_group(12.9) == "Child"


def test_boundary_59_point_9_is_adult():
    assert calculate_patient_age_group(59.9) == "Adult"


def test_negative_age_returns_none():
    assert calculate_patient_age_group(-1) is None


def test_small_negative_returns_none():
    assert calculate_patient_age_group(-0.1) is None


def test_string_age_raises():
    with pytest.raises(TypeError):
        calculate_patient_age_group("30")


def test_none_age_raises():
    with pytest.raises(TypeError):
        calculate_patient_age_group(None)
