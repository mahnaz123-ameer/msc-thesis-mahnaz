import pytest
from doctor import remove_doctor


@pytest.fixture
def doctors():
    return {
        "D1": {"name": "Dr. Ali", "active": True},
        "D2": {"name": "Dr. Sara", "active": False},
    }


def test_remove_existing_doctor_returns_success(doctors):
    assert remove_doctor(doctors, "D1") == (True, "Doctor removed")


def test_remove_deletes_doctor_from_dict(doctors):
    remove_doctor(doctors, "D1")
    assert "D1" not in doctors


def test_remove_keeps_other_doctors(doctors):
    remove_doctor(doctors, "D1")
    assert doctors == {"D2": {"name": "Dr. Sara", "active": False}}


def test_remove_inactive_doctor(doctors):
    assert remove_doctor(doctors, "D2") == (True, "Doctor removed")
    assert "D2" not in doctors


def test_remove_last_doctor_leaves_empty_dict():
    doctors = {"D1": {"name": "Dr. Only"}}
    remove_doctor(doctors, "D1")
    assert doctors == {}


def test_remove_same_doctor_twice(doctors):
    assert remove_doctor(doctors, "D1") == (True, "Doctor removed")
    assert remove_doctor(doctors, "D1") == (False, "Doctor not found")


def test_remove_unknown_doctor(doctors):
    assert remove_doctor(doctors, "D99") == (False, "Doctor not found")


def test_remove_unknown_doctor_does_not_modify(doctors):
    before = dict(doctors)
    remove_doctor(doctors, "D99")
    assert doctors == before


def test_remove_from_empty_dict():
    assert remove_doctor({}, "D1") == (False, "Doctor not found")


def test_remove_none_doctor_id(doctors):
    assert remove_doctor(doctors, None) == (False, "Doctor not found")


def test_remove_id_is_case_sensitive(doctors):
    assert remove_doctor(doctors, "d1") == (False, "Doctor not found")
    assert "D1" in doctors


def test_remove_unhashable_id_raises_type_error(doctors):
    with pytest.raises(TypeError):
        remove_doctor(doctors, ["D1"])
