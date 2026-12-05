import pytest
from doctor import update_consultation_fee


def _doctors():
    return {"D1": {"name": "Dr. Smith", "consultation_fee": 100}}


def test_update_fee_success():
    doctors = _doctors()
    assert update_consultation_fee(doctors, "D1", 150) == (True, "Fee updated")
    assert doctors["D1"]["consultation_fee"] == 150


def test_update_fee_float_value():
    doctors = _doctors()
    assert update_consultation_fee(doctors, "D1", 99.5) == (True, "Fee updated")
    assert doctors["D1"]["consultation_fee"] == 99.5


def test_update_fee_small_positive():
    doctors = _doctors()
    ok, _ = update_consultation_fee(doctors, "D1", 0.01)
    assert ok is True
    assert doctors["D1"]["consultation_fee"] == 0.01


def test_update_fee_doctor_not_found():
    doctors = _doctors()
    assert update_consultation_fee(doctors, "D99", 150) == (False, "Doctor not found")
    assert doctors["D1"]["consultation_fee"] == 100


def test_update_fee_empty_doctors():
    assert update_consultation_fee({}, "D1", 100) == (False, "Doctor not found")


def test_update_fee_zero_rejected():
    doctors = _doctors()
    assert update_consultation_fee(doctors, "D1", 0) == (False, "Fee must be positive")
    assert doctors["D1"]["consultation_fee"] == 100


def test_update_fee_negative_rejected():
    doctors = _doctors()
    assert update_consultation_fee(doctors, "D1", -50) == (False, "Fee must be positive")
    assert doctors["D1"]["consultation_fee"] == 100


def test_doctor_not_found_checked_before_fee():
    assert update_consultation_fee({}, "D1", -1) == (False, "Doctor not found")


def test_update_fee_adds_key_if_missing():
    doctors = {"D2": {"name": "Dr. Who"}}
    assert update_consultation_fee(doctors, "D2", 200) == (True, "Fee updated")
    assert doctors["D2"]["consultation_fee"] == 200


def test_update_fee_does_not_affect_other_doctors():
    doctors = {"D1": {"consultation_fee": 100}, "D2": {"consultation_fee": 80}}
    update_consultation_fee(doctors, "D1", 300)
    assert doctors["D2"]["consultation_fee"] == 80


def test_update_fee_non_numeric_raises():
    doctors = _doctors()
    with pytest.raises(TypeError):
        update_consultation_fee(doctors, "D1", "abc")


def test_update_fee_none_raises():
    doctors = _doctors()
    with pytest.raises(TypeError):
        update_consultation_fee(doctors, "D1", None)
