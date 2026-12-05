import pytest
from doctor import increment_patients_seen


@pytest.fixture
def doctors():
    return {
        "D1": {"name": "Dr. Ali", "consultation_fee": 2000, "active": True, "patients_seen": 0},
        "D2": {"name": "Dr. Sara", "consultation_fee": 1500, "active": True, "patients_seen": 41},
    }


def test_increment_returns_success(doctors):
    assert increment_patients_seen(doctors, "D1") == (True, "Patient count updated")


def test_increment_from_zero(doctors):
    increment_patients_seen(doctors, "D1")
    assert doctors["D1"]["patients_seen"] == 1


def test_increment_from_existing_count(doctors):
    increment_patients_seen(doctors, "D2")
    assert doctors["D2"]["patients_seen"] == 42


def test_increment_multiple_times(doctors):
    for _ in range(5):
        increment_patients_seen(doctors, "D1")
    assert doctors["D1"]["patients_seen"] == 5


def test_increment_does_not_affect_other_doctors(doctors):
    increment_patients_seen(doctors, "D1")
    assert doctors["D2"]["patients_seen"] == 41


def test_increment_inactive_doctor_still_increments(doctors):
    doctors["D1"]["active"] = False
    assert increment_patients_seen(doctors, "D1") == (True, "Patient count updated")
    assert doctors["D1"]["patients_seen"] == 1


def test_increment_unknown_doctor(doctors):
    assert increment_patients_seen(doctors, "D99") == (False, "Doctor not found")


def test_increment_unknown_doctor_does_not_modify(doctors):
    before = {k: dict(v) for k, v in doctors.items()}
    increment_patients_seen(doctors, "D99")
    assert doctors == before


def test_increment_empty_doctors():
    assert increment_patients_seen({}, "D1") == (False, "Doctor not found")


def test_increment_none_doctor_id(doctors):
    assert increment_patients_seen(doctors, None) == (False, "Doctor not found")


def test_increment_missing_patients_seen_key_raises_key_error():
    doctors = {"D1": {"name": "Dr. X"}}
    with pytest.raises(KeyError):
        increment_patients_seen(doctors, "D1")


def test_increment_non_numeric_count_raises_type_error():
    doctors = {"D1": {"patients_seen": "five"}}
    with pytest.raises(TypeError):
        increment_patients_seen(doctors, "D1")


def test_increment_unhashable_id_raises_type_error(doctors):
    with pytest.raises(TypeError):
        increment_patients_seen(doctors, {"id": "D1"})
