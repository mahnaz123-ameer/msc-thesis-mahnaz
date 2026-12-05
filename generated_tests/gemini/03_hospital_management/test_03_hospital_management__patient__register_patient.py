import pytest
from patient import register_patient


def test_register_patient_success():
    patients = {}
    success, msg = register_patient(
        patients, "P001", "Alice", 30, "Female", "O+", "555-1234"
    )
    assert success is True
    assert msg == "Patient registered"
    assert patients["P001"] == {
        "name": "Alice",
        "age": 30,
        "gender": "Female",
        "blood_group": "O+",
        "phone": "555-1234",
        "medical_history": [],
        "admitted": False,
        "ward": None,
        "allergies": [],
    }


def test_register_patient_duplicate_id():
    patients = {"P001": {"name": "Existing"}}
    success, msg = register_patient(
        patients, "P001", "Alice", 30, "Female", "O+", "555-1234"
    )
    assert success is False
    assert msg == "Patient ID already exists"
    assert patients["P001"] == {"name": "Existing"}


@pytest.mark.parametrize("age", [0, 150])
def test_register_patient_age_boundaries(age):
    patients = {}
    success, msg = register_patient(
        patients, "P001", "Alice", age, "Other", "A+", "555-0000"
    )
    assert success is True
    assert msg == "Patient registered"
    assert patients["P001"]["age"] == age


@pytest.mark.parametrize("age", [-1, -100, 151, 200])
def test_register_patient_invalid_age(age):
    patients = {}
    success, msg = register_patient(
        patients, "P001", "Alice", age, "Male", "A+", "555-0000"
    )
    assert success is False
    assert msg == "Invalid age"
    assert "P001" not in patients


@pytest.mark.parametrize("gender", ["Male", "Female", "Other"])
def test_register_patient_valid_genders(gender):
    patients = {}
    success, msg = register_patient(
        patients, "P001", "Alex", 25, gender, "B+", "555-0000"
    )
    assert success is True
    assert patients["P001"]["gender"] == gender


@pytest.mark.parametrize("gender", ["Unknown", "male", "", None])
def test_register_patient_invalid_gender(gender):
    patients = {}
    success, msg = register_patient(
        patients, "P001", "Alex", 25, gender, "B+", "555-0000"
    )
    assert success is False
    assert msg == "Invalid gender"


@pytest.mark.parametrize("blood_group", ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"])
def test_register_patient_valid_blood_groups(blood_group):
    patients = {}
    success, msg = register_patient(
        patients, "P001", "Alex", 25, "Other", blood_group, "555-0000"
    )
    assert success is True
    assert patients["P001"]["blood_group"] == blood_group


@pytest.mark.parametrize("blood_group", ["X+", "o+", "A", "", None])
def test_register_patient_invalid_blood_group(blood_group):
    patients = {}
    success, msg = register_patient(
        patients, "P001", "Alex", 25, "Other", blood_group, "555-0000"
    )
    assert success is False
    assert msg == "Invalid blood group"


def test_register_patient_invalid_age_type():
    with pytest.raises(TypeError):
        register_patient({}, "P001", "Alice", None, "Female", "O+", "555-1234")
