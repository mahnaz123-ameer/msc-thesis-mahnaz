import pytest
from patient import update_phone


@pytest.fixture
def patients():
    return {
        "P1": {"name": "Ali", "phone": "0300-1111111"},
        "P2": {"name": "Sara", "phone": "0311-2222222"},
    }


def test_update_phone_returns_success(patients):
    assert update_phone(patients, "P1", "0333-9999999") == (True, "Phone updated")


def test_update_phone_changes_value(patients):
    update_phone(patients, "P1", "0333-9999999")
    assert patients["P1"]["phone"] == "0333-9999999"


def test_update_phone_does_not_affect_other_fields(patients):
    update_phone(patients, "P1", "0333-9999999")
    assert patients["P1"]["name"] == "Ali"


def test_update_phone_does_not_affect_other_patients(patients):
    update_phone(patients, "P1", "0333-9999999")
    assert patients["P2"]["phone"] == "0311-2222222"


def test_update_phone_same_value(patients):
    assert update_phone(patients, "P1", "0300-1111111") == (True, "Phone updated")
    assert patients["P1"]["phone"] == "0300-1111111"


def test_update_phone_empty_string_accepted(patients):
    assert update_phone(patients, "P1", "") == (True, "Phone updated")
    assert patients["P1"]["phone"] == ""


def test_update_phone_none_value_accepted(patients):
    assert update_phone(patients, "P1", None) == (True, "Phone updated")
    assert patients["P1"]["phone"] is None


def test_update_phone_adds_key_if_missing():
    patients = {"P1": {"name": "Ali"}}
    assert update_phone(patients, "P1", "0300-0000000") == (True, "Phone updated")
    assert patients["P1"]["phone"] == "0300-0000000"


def test_update_phone_multiple_times(patients):
    update_phone(patients, "P1", "1")
    update_phone(patients, "P1", "2")
    assert patients["P1"]["phone"] == "2"


def test_update_phone_unknown_patient(patients):
    assert update_phone(patients, "P99", "0333-9999999") == (False, "Patient not found")


def test_update_phone_unknown_patient_no_change(patients):
    before = {k: dict(v) for k, v in patients.items()}
    update_phone(patients, "P99", "0333-9999999")
    assert patients == before


def test_update_phone_empty_patients():
    assert update_phone({}, "P1", "123") == (False, "Patient not found")


def test_update_phone_unhashable_id_raises_type_error(patients):
    with pytest.raises(TypeError):
        update_phone(patients, ["P1"], "123")
