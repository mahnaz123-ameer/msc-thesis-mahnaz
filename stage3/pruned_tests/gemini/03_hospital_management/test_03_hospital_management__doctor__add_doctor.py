import pytest
from doctor import add_doctor


def test_add_doctor_success():
    doctors = {}
    ok, msg = add_doctor(doctors, "D001", "Dr. Smith", "Cardiology", "MD", 10, 500)
    assert ok is True
    assert msg == "Doctor added"
    assert doctors["D001"] == {
        "name": "Dr. Smith",
        "specialization": "Cardiology",
        "degree": "MD",
        "experience_years": 10,
        "consultation_fee": 500,
        "active": True,
        "rating": [],
        "patients_seen": 0,
    }


def test_add_doctor_zero_experience_allowed():
    doctors = {}
    ok, msg = add_doctor(doctors, "D002", "Dr. Lee", "Pediatrics", "MBBS", 0, 300)
    assert ok is True
    assert msg == "Doctor added"
    assert doctors["D002"]["experience_years"] == 0


def test_add_doctor_duplicate_id():
    doctors = {"D001": {"name": "Existing"}}
    ok, msg = add_doctor(doctors, "D001", "Dr. New", "Neurology", "MD", 5, 400)
    assert ok is False
    assert msg == "Doctor ID already exists"
    assert doctors["D001"] == {"name": "Existing"}


def test_add_doctor_negative_experience():
    doctors = {}
    ok, msg = add_doctor(doctors, "D003", "Dr. Ray", "ENT", "MBBS", -1, 200)
    assert ok is False
    assert msg == "Invalid experience"
    assert "D003" not in doctors


def test_add_doctor_zero_fee():
    doctors = {}
    ok, msg = add_doctor(doctors, "D004", "Dr. Kim", "Ortho", "MS", 4, 0)
    assert ok is False
    assert msg == "Invalid consultation fee"
    assert "D004" not in doctors


def test_add_doctor_negative_fee():
    doctors = {}
    ok, msg = add_doctor(doctors, "D005", "Dr. Pat", "Derm", "MD", 4, -50)
    assert ok is False
    assert msg == "Invalid consultation fee"
    assert "D005" not in doctors


def test_add_doctor_invalid_fee_type_raises():
    doctors = {}
    with pytest.raises(TypeError):
        add_doctor(doctors, "D006", "Dr. Jo", "GP", "MBBS", 2, "500")
