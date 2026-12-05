import pytest
from doctor import reactivate_doctor


@pytest.fixture
def doctors():
    return {
        "D1": {"name": "Dr. Ali", "consultation_fee": 2000, "active": False, "patients_seen": 7},
        "D2": {"name": "Dr. Sara", "consultation_fee": 1500, "active": True, "patients_seen": 0},
    }


def test_reactivate_inactive_doctor_returns_success(doctors):
    assert reactivate_doctor(doctors, "D1") == (True, "Doctor reactivated")


def test_reactivate_sets_active_true(doctors):
    reactivate_doctor(doctors, "D1")
    assert doctors["D1"]["active"] is True


def test_reactivate_already_active_doctor(doctors):
    assert reactivate_doctor(doctors, "D2") == (True, "Doctor reactivated")
    assert doctors["D2"]["active"] is True


def test_reactivate_twice_is_idempotent(doctors):
    reactivate_doctor(doctors, "D1")
    assert reactivate_doctor(doctors, "D1") == (True, "Doctor reactivated")
    assert doctors["D1"]["active"] is True


def test_reactivate_does_not_change_other_fields(doctors):
    reactivate_doctor(doctors, "D1")
    assert doctors["D1"]["name"] == "Dr. Ali"
    assert doctors["D1"]["consultation_fee"] == 2000
    assert doctors["D1"]["patients_seen"] == 7


def test_reactivate_does_not_affect_other_doctors(doctors):
    doctors["D2"]["active"] = False
    reactivate_doctor(doctors, "D1")
    assert doctors["D2"]["active"] is False


def test_reactivate_adds_active_key_if_missing():
    doctors = {"D1": {"name": "Dr. NoFlag"}}
    assert reactivate_doctor(doctors, "D1") == (True, "Doctor reactivated")
    assert doctors["D1"]["active"] is True


def test_reactivate_unknown_doctor(doctors):
    assert reactivate_doctor(doctors, "D99") == (False, "Doctor not found")


def test_reactivate_unknown_doctor_does_not_modify(doctors):
    before = {k: dict(v) for k, v in doctors.items()}
    reactivate_doctor(doctors, "D99")
    assert doctors == before


def test_reactivate_empty_doctors():
    assert reactivate_doctor({}, "D1") == (False, "Doctor not found")


def test_reactivate_none_doctor_id(doctors):
    assert reactivate_doctor(doctors, None) == (False, "Doctor not found")


def test_reactivate_unhashable_id_raises_type_error(doctors):
    with pytest.raises(TypeError):
        reactivate_doctor(doctors, ["D1"])
