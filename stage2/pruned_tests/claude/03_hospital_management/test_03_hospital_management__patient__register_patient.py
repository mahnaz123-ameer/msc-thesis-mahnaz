import pytest
from patient import register_patient


def test_register_success():
    patients = {}
    ok, msg = register_patient(patients, "P1", "Alice", 30, "Female", "A+", "555-1234")
    assert ok is True
    assert msg == "Patient registered"
    assert "P1" in patients


def test_registered_record_fields():
    patients = {}
    register_patient(patients, "P1", "Alice", 30, "Female", "A+", "555")
    assert patients["P1"] == {
        "name": "Alice", "age": 30, "gender": "Female",
        "blood_group": "A+", "phone": "555",
        "medical_history": [], "admitted": False,
        "ward": None, "allergies": [],
    }


def test_lists_are_independent():
    patients = {}
    register_patient(patients, "P1", "A", 1, "Male", "O+", "1")
    register_patient(patients, "P2", "B", 2, "Male", "O+", "2")
    patients["P1"]["allergies"].append("peanuts")
    assert patients["P2"]["allergies"] == []
    assert patients["P1"]["medical_history"] is not patients["P2"]["medical_history"]


def test_duplicate_id_rejected():
    patients = {}
    register_patient(patients, "P1", "Alice", 30, "Female", "A+", "555")
    ok, msg = register_patient(patients, "P1", "Bob", 40, "Male", "B+", "666")
    assert ok is False
    assert msg == "Patient ID already exists"
    assert patients["P1"]["name"] == "Alice"


def test_duplicate_checked_before_age():
    patients = {"P1": {}}
    assert register_patient(patients, "P1", "X", -5, "Bad", "Z", "0") == (False, "Patient ID already exists")


@pytest.mark.parametrize("age", [0, 1, 75, 150])
def test_valid_age_boundaries(age):
    patients = {}
    ok, _ = register_patient(patients, "P1", "X", age, "Other", "O-", "0")
    assert ok is True


@pytest.mark.parametrize("age", [-1, 151, -100, 1000])
def test_invalid_age(age):
    patients = {}
    assert register_patient(patients, "P1", "X", age, "Male", "A+", "0") == (False, "Invalid age")
    assert patients == {}


def test_float_age_accepted():
    patients = {}
    ok, _ = register_patient(patients, "P1", "X", 0.5, "Male", "A+", "0")
    assert ok is True


@pytest.mark.parametrize("gender", ["Male", "Female", "Other"])
def test_valid_genders(gender):
    patients = {}
    assert register_patient(patients, "P1", "X", 20, gender, "A+", "0")[0] is True


@pytest.mark.parametrize("gender", ["male", "F", "", None, "Unknown"])
def test_invalid_gender(gender):
    patients = {}
    assert register_patient(patients, "P1", "X", 20, gender, "A+", "0") == (False, "Invalid gender")
    assert patients == {}


@pytest.mark.parametrize("bg", ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"])
def test_valid_blood_groups(bg):
    patients = {}
    assert register_patient(patients, "P1", "X", 20, "Male", bg, "0")[0] is True
    assert patients["P1"]["blood_group"] == bg


@pytest.mark.parametrize("bg", ["a+", "C+", "AB", "", None, "O"])
def test_invalid_blood_group(bg):
    patients = {}
    assert register_patient(patients, "P1", "X", 20, "Male", bg, "0") == (False, "Invalid blood group")
    assert patients == {}


def test_age_checked_before_gender():
    assert register_patient({}, "P1", "X", 200, "bad", "bad", "0") == (False, "Invalid age")


def test_gender_checked_before_blood_group():
    assert register_patient({}, "P1", "X", 20, "bad", "bad", "0") == (False, "Invalid gender")


def test_multiple_registrations():
    patients = {}
    register_patient(patients, "P1", "A", 10, "Male", "A+", "1")
    register_patient(patients, "P2", "B", 20, "Female", "B+", "2")
    assert set(patients) == {"P1", "P2"}


def test_age_none_raises_type_error():
    with pytest.raises(TypeError):
        register_patient({}, "P1", "X", None, "Male", "A+", "0")


def test_age_string_raises_type_error():
    with pytest.raises(TypeError):
        register_patient({}, "P1", "X", "30", "Male", "A+", "0")


def test_none_patients_raises():
    with pytest.raises(TypeError):
        register_patient(None, "P1", "X", 30, "Male", "A+", "0")
