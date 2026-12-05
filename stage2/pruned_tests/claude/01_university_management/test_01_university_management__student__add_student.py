import copy

import pytest

from student import add_student


# ---------- Helpers ----------

def valid_args(**overrides):
    args = {
        "student_id": "S001",
        "name": "Alice Rahman",
        "age": 20,
        "email": "alice@uni.edu",
        "program": "CSE",
        "year": 2,
    }
    args.update(overrides)
    return args


def call(students, **overrides):
    a = valid_args(**overrides)
    return add_student(
        students,
        a["student_id"],
        a["name"],
        a["age"],
        a["email"],
        a["program"],
        a["year"],
    )


# ---------- Normal cases ----------

def test_add_valid_student_returns_success():
    students = {}
    assert call(students) == (True, "Student added successfully")


def test_add_valid_student_stores_full_record():
    students = {}
    call(students)
    assert students == {
        "S001": {
            "name": "Alice Rahman",
            "age": 20,
            "email": "alice@uni.edu",
            "program": "CSE",
            "year": 2,
            "active": True,
            "cgpa": 0.0,
        }
    }


def test_new_student_is_active_by_default():
    students = {}
    call(students)
    assert students["S001"]["active"] is True


def test_new_student_cgpa_starts_at_zero():
    students = {}
    call(students)
    assert students["S001"]["cgpa"] == 0.0
    assert isinstance(students["S001"]["cgpa"], float)


def test_name_is_stripped():
    students = {}
    call(students, name="   Bob Karim  ")
    assert students["S001"]["name"] == "Bob Karim"


def test_email_is_lowercased():
    students = {}
    call(students, email="Alice.Rahman@UNI.EDU")
    assert students["S001"]["email"] == "alice.rahman@uni.edu"


def test_program_is_stored_unchanged():
    students = {}
    call(students, program="  Electrical Eng ")
    assert students["S001"]["program"] == "  Electrical Eng "


def test_multiple_students_can_be_added():
    students = {}
    assert call(students, student_id="S001")[0] is True
    assert call(students, student_id="S002", email="b@uni.edu")[0] is True
    assert set(students) == {"S001", "S002"}


def test_existing_students_are_not_modified():
    existing = {"name": "Old", "age": 30, "email": "o@x.com",
                "program": "BBA", "year": 3, "active": False, "cgpa": 3.2}
    students = {"S999": copy.deepcopy(existing)}
    call(students)
    assert students["S999"] == existing


def test_integer_student_id_is_accepted():
    students = {}
    assert call(students, student_id=1001) == (True, "Student added successfully")
    assert 1001 in students


# ---------- Edge cases: age boundaries ----------

def test_minimum_age_16_is_accepted():
    students = {}
    assert call(students, age=16)[0] is True


def test_maximum_age_60_is_accepted():
    students = {}
    assert call(students, age=60)[0] is True


def test_age_15_is_rejected():
    students = {}
    assert call(students, age=15) == (False, "Age must be between 16 and 60")
    assert students == {}


def test_age_61_is_rejected():
    students = {}
    assert call(students, age=61) == (False, "Age must be between 16 and 60")
    assert students == {}


def test_negative_age_is_rejected():
    assert call({}, age=-5) == (False, "Age must be between 16 and 60")


def test_float_age_within_range_is_accepted():
    students = {}
    assert call(students, age=18.5)[0] is True
    assert students["S001"]["age"] == 18.5


def test_float_age_just_below_minimum_is_rejected():
    assert call({}, age=15.99) == (False, "Age must be between 16 and 60")


# ---------- Edge cases: year boundaries ----------

def test_year_1_is_accepted():
    assert call({}, year=1)[0] is True


def test_year_6_is_accepted():
    assert call({}, year=6)[0] is True


def test_year_0_is_rejected():
    students = {}
    assert call(students, year=0) == (False, "Year must be between 1 and 6")
    assert students == {}


def test_year_7_is_rejected():
    students = {}
    assert call(students, year=7) == (False, "Year must be between 1 and 6")
    assert students == {}


def test_negative_year_is_rejected():
    assert call({}, year=-1) == (False, "Year must be between 1 and 6")


# ---------- Edge cases: duplicate ID ----------

def test_duplicate_student_id_is_rejected():
    students = {}
    call(students)
    result = call(students, name="Other", email="other@uni.edu")
    assert result == (False, "Student ID already exists")


def test_duplicate_student_id_does_not_overwrite():
    students = {}
    call(students)
    before = copy.deepcopy(students)
    call(students, name="Other", email="other@uni.edu")
    assert students == before


def test_duplicate_id_checked_before_other_validation():
    students = {"S001": {}}
    result = call(students, name="", age=5, email="bad", year=99)
    assert result == (False, "Student ID already exists")


# ---------- Edge cases: name ----------

def test_empty_name_is_rejected():
    students = {}
    assert call(students, name="") == (False, "Name cannot be empty")
    assert students == {}


def test_whitespace_only_name_is_rejected():
    assert call({}, name="   ") == (False, "Name cannot be empty")


def test_tab_and_newline_name_is_rejected():
    assert call({}, name="\t\n") == (False, "Name cannot be empty")


def test_none_name_is_rejected():
    assert call({}, name=None) == (False, "Name cannot be empty")


def test_single_character_name_is_accepted():
    students = {}
    assert call(students, name="A")[0] is True
    assert students["S001"]["name"] == "A"


def test_name_checked_before_age():
    assert call({}, name="", age=5) == (False, "Name cannot be empty")


# ---------- Edge cases: email ----------

def test_email_without_at_is_rejected():
    students = {}
    assert call(students, email="alice.uni.edu") == (False, "Invalid email address")
    assert students == {}


def test_email_without_dot_is_rejected():
    assert call({}, email="alice@uniedu") == (False, "Invalid email address")


def test_empty_email_is_rejected():
    assert call({}, email="") == (False, "Invalid email address")


def test_minimal_email_with_at_and_dot_is_accepted():
    assert call({}, email="a@b.c")[0] is True


def test_age_checked_before_email():
    assert call({}, age=10, email="bad") == (False, "Age must be between 16 and 60")


def test_email_checked_before_year():
    assert call({}, email="bad", year=0) == (False, "Invalid email address")


# ---------- Return value shape ----------

def test_return_value_is_two_tuple_of_bool_and_str():
    result = call({})
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)


# ---------- Invalid input types ----------

def test_none_students_raises_type_error():
    with pytest.raises(TypeError):
        call(None)


def test_unhashable_student_id_raises_type_error():
    with pytest.raises(TypeError):
        call({}, student_id=["S001"])


def test_non_string_name_raises_attribute_error():
    with pytest.raises(AttributeError):
        call({}, name=12345)


def test_none_age_raises_type_error():
    with pytest.raises(TypeError):
        call({}, age=None)


def test_string_age_raises_type_error():
    with pytest.raises(TypeError):
        call({}, age="20")


def test_none_email_raises_type_error():
    with pytest.raises(TypeError):
        call({}, email=None)


def test_none_year_raises_type_error():
    with pytest.raises(TypeError):
        call({}, year=None)


def test_string_year_raises_type_error():
    with pytest.raises(TypeError):
        call({}, year="2")


def test_failed_type_check_leaves_students_unchanged():
    students = {}
    with pytest.raises(TypeError):
        call(students, year=None)
    assert students == {}


# ---------- Parametrized validation table ----------

@pytest.mark.parametrize(
    "overrides, expected",
    [
        ({}, (True, "Student added successfully")),
        ({"name": ""}, (False, "Name cannot be empty")),
        ({"name": "  "}, (False, "Name cannot be empty")),
        ({"age": 15}, (False, "Age must be between 16 and 60")),
        ({"age": 61}, (False, "Age must be between 16 and 60")),
        ({"email": "noatsign.com"}, (False, "Invalid email address")),
        ({"email": "no@dot"}, (False, "Invalid email address")),
        ({"year": 0}, (False, "Year must be between 1 and 6")),
        ({"year": 7}, (False, "Year must be between 1 and 6")),
        ({"age": 16, "year": 1}, (True, "Student added successfully")),
        ({"age": 60, "year": 6}, (True, "Student added successfully")),
    ],
)
def test_validation_table(overrides, expected):
    assert call({}, **overrides) == expected
