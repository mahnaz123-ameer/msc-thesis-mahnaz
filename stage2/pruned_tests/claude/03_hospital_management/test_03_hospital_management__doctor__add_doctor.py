import pytest
from doctor import add_doctor


def test_add_new_doctor_success():
    doctors = {}
    result = add_doctor(doctors, "D1", "Dr. Smith", "Cardiology", "MBBS", 10, 1500)
    assert result == (True, "Doctor added")
    assert "D1" in doctors


def test_new_doctor_record_fields():
    doctors = {}
    add_doctor(doctors, "D1", "Dr. Smith", "Cardiology", "MD", 10, 1500)
    assert doctors["D1"] == {
        "name": "Dr. Smith", "specialization": "Cardiology",
        "degree": "MD", "experience_years": 10,
        "consultation_fee": 1500, "active": True,
        "rating": [], "patients_seen": 0,
    }


def test_add_multiple_doctors():
    doctors = {}
    add_doctor(doctors, "D1", "A", "Cardiology", "MD", 1, 100)
    add_doctor(doctors, "D2", "B", "Neurology", "MD", 2, 200)
    assert set(doctors) == {"D1", "D2"}


def test_rating_lists_are_independent():
    doctors = {}
    add_doctor(doctors, "D1", "A", "X", "MD", 1, 100)
    add_doctor(doctors, "D2", "B", "Y", "MD", 1, 100)
    doctors["D1"]["rating"].append(5)
    assert doctors["D2"]["rating"] == []


def test_duplicate_id_rejected():
    doctors = {}
    add_doctor(doctors, "D1", "A", "X", "MD", 5, 100)
    result = add_doctor(doctors, "D1", "B", "Y", "MD", 6, 200)
    assert result == (False, "Doctor ID already exists")
    assert doctors["D1"]["name"] == "A"


def test_zero_experience_allowed():
    doctors = {}
    assert add_doctor(doctors, "D1", "A", "X", "MBBS", 0, 100) == (True, "Doctor added")


def test_negative_experience_rejected():
    doctors = {}
    assert add_doctor(doctors, "D1", "A", "X", "MBBS", -1, 100) == (False, "Invalid experience")
    assert doctors == {}


def test_zero_fee_rejected():
    doctors = {}
    assert add_doctor(doctors, "D1", "A", "X", "MBBS", 5, 0) == (False, "Invalid consultation fee")
    assert doctors == {}


def test_negative_fee_rejected():
    doctors = {}
    assert add_doctor(doctors, "D1", "A", "X", "MBBS", 5, -100) == (False, "Invalid consultation fee")


def test_small_positive_fee_allowed():
    doctors = {}
    assert add_doctor(doctors, "D1", "A", "X", "MBBS", 5, 0.01)[0] is True


def test_duplicate_checked_before_experience():
    doctors = {"D1": {}}
    assert add_doctor(doctors, "D1", "A", "X", "MBBS", -1, -1) == (False, "Doctor ID already exists")


def test_experience_checked_before_fee():
    assert add_doctor({}, "D1", "A", "X", "MBBS", -1, 0) == (False, "Invalid experience")


def test_string_experience_raises_type_error():
    with pytest.raises(TypeError):
        add_doctor({}, "D1", "A", "X", "MBBS", "5", 100)


def test_none_doctors_raises_type_error():
    with pytest.raises(TypeError):
        add_doctor(None, "D1", "A", "X", "MBBS", 5, 100)
