import pytest
from doctor import update_consultation_fee


def test_update_fee_success():
    doctors = {"D1": {"name": "Dr. Alice", "consultation_fee": 100}}
    ok, msg = update_consultation_fee(doctors, "D1", 150)
    assert ok is True
    assert msg == "Fee updated"
    assert doctors["D1"]["consultation_fee"] == 150


def test_update_fee_float_success():
    doctors = {"D1": {"consultation_fee": 100}}
    ok, msg = update_consultation_fee(doctors, "D1", 0.01)
    assert ok is True
    assert msg == "Fee updated"
    assert doctors["D1"]["consultation_fee"] == 0.01


def test_doctor_not_found():
    doctors = {"D1": {"consultation_fee": 100}}
    ok, msg = update_consultation_fee(doctors, "D999", 150)
    assert ok is False
    assert msg == "Doctor not found"
    assert doctors["D1"]["consultation_fee"] == 100


def test_empty_doctors():
    ok, msg = update_consultation_fee({}, "D1", 100)
    assert ok is False
    assert msg == "Doctor not found"


def test_zero_fee_rejected():
    doctors = {"D1": {"consultation_fee": 100}}
    ok, msg = update_consultation_fee(doctors, "D1", 0)
    assert ok is False
    assert msg == "Fee must be positive"
    assert doctors["D1"]["consultation_fee"] == 100


def test_negative_fee_rejected():
    doctors = {"D1": {"consultation_fee": 100}}
    ok, msg = update_consultation_fee(doctors, "D1", -50)
    assert ok is False
    assert msg == "Fee must be positive"
    assert doctors["D1"]["consultation_fee"] == 100


def test_invalid_doctors_none_raises():
    with pytest.raises(TypeError):
        update_consultation_fee(None, "D1", 100)


def test_invalid_fee_none_raises():
    doctors = {"D1": {"consultation_fee": 100}}
    with pytest.raises(TypeError):
        update_consultation_fee(doctors, "D1", None)


def test_invalid_fee_string_raises():
    doctors = {"D1": {"consultation_fee": 100}}
    with pytest.raises(TypeError):
        update_consultation_fee(doctors, "D1", "100")
