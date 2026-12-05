import pytest
from doctor import is_doctor_active


@pytest.fixture
def doctors():
    return {
        "D1": {"name": "Dr. Ali", "active": True},
        "D2": {"name": "Dr. Sara", "active": False},
    }


def test_active_doctor_returns_true(doctors):
    assert is_doctor_active(doctors, "D1") is True


def test_inactive_doctor_returns_false(doctors):
    assert is_doctor_active(doctors, "D2") is False


def test_unknown_doctor_returns_false(doctors):
    assert is_doctor_active(doctors, "D99") is False


def test_empty_doctors_returns_false():
    assert is_doctor_active({}, "D1") is False


def test_none_doctor_id_returns_false(doctors):
    assert is_doctor_active(doctors, None) is False


def test_doctor_id_is_case_sensitive(doctors):
    assert is_doctor_active(doctors, "d1") is False


def test_status_change_is_reflected(doctors):
    doctors["D2"]["active"] = True
    assert is_doctor_active(doctors, "D2") is True


def test_returns_stored_value_as_is():
    doctors = {"D1": {"active": 1}}
    assert is_doctor_active(doctors, "D1") == 1


def test_does_not_modify_doctors(doctors):
    before = {k: dict(v) for k, v in doctors.items()}
    is_doctor_active(doctors, "D1")
    assert doctors == before


def test_missing_active_key_raises_key_error():
    doctors = {"D1": {"name": "Dr. X"}}
    with pytest.raises(KeyError):
        is_doctor_active(doctors, "D1")


def test_unhashable_id_raises_type_error(doctors):
    with pytest.raises(TypeError):
        is_doctor_active(doctors, ["D1"])
