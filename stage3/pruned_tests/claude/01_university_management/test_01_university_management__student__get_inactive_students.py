import pytest
from student import get_inactive_students


@pytest.fixture
def students():
    return {
        "S1": {"name": "Alice", "active": True},
        "S2": {"name": "Bob", "active": False},
        "S3": {"name": "Carol", "active": False},
    }


def test_returns_only_inactive(students):
    assert set(get_inactive_students(students)) == {"S2", "S3"}


def test_values_are_original_records(students):
    assert get_inactive_students(students)["S2"] is students["S2"]


def test_all_active_returns_empty():
    assert get_inactive_students({"A": {"active": True}}) == {}


def test_all_inactive_returns_all():
    s = {"A": {"active": False}, "B": {"active": False}}
    assert get_inactive_students(s) == s


def test_empty_dict():
    assert get_inactive_students({}) == {}


def test_falsy_active_values_count_as_inactive():
    s = {"A": {"active": 0}, "B": {"active": None}, "C": {"active": ""}, "D": {"active": 1}}
    assert set(get_inactive_students(s)) == {"A", "B", "C"}


def test_does_not_mutate_input(students):
    before = {k: dict(v) for k, v in students.items()}
    result = get_inactive_students(students)
    assert result is not students
    assert students == before


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        get_inactive_students({"S1": {"name": "X"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_inactive_students(None)
