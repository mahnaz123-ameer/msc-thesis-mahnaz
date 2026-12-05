import pytest
from student import get_active_students


@pytest.fixture
def students():
    return {
        "S1": {"name": "Alice", "active": True},
        "S2": {"name": "Bob", "active": False},
        "S3": {"name": "Carol", "active": True},
    }


def test_returns_only_active(students):
    result = get_active_students(students)
    assert set(result) == {"S1", "S3"}


def test_values_are_same_objects(students):
    result = get_active_students(students)
    assert result["S1"] is students["S1"]


def test_all_active():
    s = {"A": {"active": True}, "B": {"active": True}}
    assert get_active_students(s) == s


def test_none_active():
    s = {"A": {"active": False}, "B": {"active": False}}
    assert get_active_students(s) == {}


def test_empty_dict():
    assert get_active_students({}) == {}


def test_truthy_falsy_active_values():
    s = {"A": {"active": 1}, "B": {"active": 0}, "C": {"active": None}, "D": {"active": "yes"}}
    assert set(get_active_students(s)) == {"A", "D"}


def test_returns_new_dict_and_does_not_mutate(students):
    before = {k: dict(v) for k, v in students.items()}
    result = get_active_students(students)
    assert result is not students
    assert students == before


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        get_active_students({"S1": {"name": "X"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_active_students(None)


def test_list_input_raises():
    with pytest.raises(AttributeError):
        get_active_students([{"active": True}])
