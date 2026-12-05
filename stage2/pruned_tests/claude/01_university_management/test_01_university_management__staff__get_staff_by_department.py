import pytest
from staff import get_staff_by_department


@pytest.fixture
def staff():
    return {
        "S1": {"name": "Alice", "department": "CS", "active": True},
        "S2": {"name": "Bob", "department": "CS", "active": False},
        "S3": {"name": "Carol", "department": "Math", "active": True},
        "S4": {"name": "Dan", "department": "CS", "active": True},
    }


def test_returns_active_staff_in_department(staff):
    result = get_staff_by_department(staff, "CS")
    assert set(result) == {"S1", "S4"}


def test_returned_values_are_original_records(staff):
    result = get_staff_by_department(staff, "Math")
    assert result == {"S3": staff["S3"]}
    assert result["S3"] is staff["S3"]


def test_excludes_inactive_staff(staff):
    assert "S2" not in get_staff_by_department(staff, "CS")


def test_unknown_department_returns_empty(staff):
    assert get_staff_by_department(staff, "Physics") == {}


def test_empty_staff_returns_empty():
    assert get_staff_by_department({}, "CS") == {}


def test_department_all_inactive_returns_empty():
    staff = {"S1": {"department": "Bio", "active": False}}
    assert get_staff_by_department(staff, "Bio") == {}


def test_department_match_is_case_sensitive(staff):
    assert get_staff_by_department(staff, "cs") == {}


def test_does_not_mutate_input(staff):
    before = {k: dict(v) for k, v in staff.items()}
    get_staff_by_department(staff, "CS")
    assert staff == before


def test_returns_new_dict(staff):
    result = get_staff_by_department(staff, "CS")
    assert result is not staff


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        get_staff_by_department({"S1": {"department": "CS"}}, "CS")


def test_missing_department_key_raises():
    with pytest.raises(KeyError):
        get_staff_by_department({"S1": {"active": True}}, "CS")


def test_none_staff_raises():
    with pytest.raises(AttributeError):
        get_staff_by_department(None, "CS")
