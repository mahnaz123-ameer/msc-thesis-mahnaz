import pytest
from doctor import deactivate_doctor


@pytest.fixture
def doctors():
    return {
        "D1": {"name": "Dr. Ali", "consultation_fee": 2000, "active": True, "patients_seen": 3},
        "D2": {"name": "Dr. Sara", "consultation_fee": 1500, "active": False, "patients_seen": 0},
    }


def test_deactivate_active_doctor_returns_success(doctors):
    assert deactivate_doctor(doctors, "D1") == (True, "Doctor deactivated")


def test_deactivate_sets_active_false(doctors):
    deactivate_doctor(doctors, "D1")
    assert doctors["D1"]["active"] is False


def test_deactivate_already_inactive_doctor(doctors):
    assert deactivate_doctor(doctors, "D2") == (True, "Doctor deactivated")
    assert doctors["D2"]["active"] is False


def test_deactivate_twice_is_idempotent(doctors):
    deactivate_doctor(doctors, "D1")
    result = deactivate_doctor(doctors, "D1")
    assert result == (True, "Doctor deactivated")
    assert doctors["D1"]["active"] is False


def test_deactivate_does_not_affect_other_fields(doctors):
    deactivate_doctor(doctors, "D1")
    assert doctors["D1"]["name"] == "Dr. Ali"
    assert doctors["D1"]["consultation_fee"] == 2000
    assert doctors["D1"]["patients_seen"] == 3


def test_deactivate_does_not_affect_other_doctors(doctors):
    doctors["D2"]["active"] = True
    deactivate_doctor(doctors, "D1")
    assert doctors["D2"]["active"] is True


def test_deactivate_adds_active_key_if_missing():
    doctors = {"D1": {"name": "Dr. NoFlag"}}
    assert deactivate_doctor(doctors, "D1") == (True, "Doctor deactivated")
    assert doctors["D1"]["active"] is False


def test_deactivate_unknown_doctor(doctors):
    assert deactivate_doctor(doctors, "D99") == (False, "Doctor not found")


def test_deactivate_unknown_doctor_does_not_modify(doctors):
    before = {k: dict(v) for k, v in doctors.items()}
    deactivate_doctor(doctors, "D99")
    assert doctors == before


def test_deactivate_empty_doctors():
    assert deactivate_doctor({}, "D1") == (False, "Doctor not found")


def test_deactivate_none_doctor_id(doctors):
    assert deactivate_doctor(doctors, None) == (False, "Doctor not found")


def test_deactivate_unhashable_id_raises_type_error(doctors):
    with pytest.raises(TypeError):
        deactivate_doctor(doctors, ["D1"])
