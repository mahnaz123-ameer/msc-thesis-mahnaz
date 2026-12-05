import pytest
from student import get_total_active_students


def test_counts_active_students():
    s = {
        "S1": {"active": True},
        "S2": {"active": False},
        "S3": {"active": True},
    }
    assert get_total_active_students(s) == 2


def test_all_active():
    s = {f"S{i}": {"active": True} for i in range(5)}
    assert get_total_active_students(s) == 5


def test_none_active():
    s = {"S1": {"active": False}, "S2": {"active": False}}
    assert get_total_active_students(s) == 0


def test_empty_dict_returns_zero():
    assert get_total_active_students({}) == 0


def test_returns_int():
    assert isinstance(get_total_active_students({"S1": {"active": True}}), int)


def test_truthy_values_counted():
    s = {"A": {"active": 1}, "B": {"active": "y"}, "C": {"active": 0}, "D": {"active": None}}
    assert get_total_active_students(s) == 2


def test_large_number_of_students():
    s = {i: {"active": i % 2 == 0} for i in range(1000)}
    assert get_total_active_students(s) == 500


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        get_total_active_students({"S1": {"name": "X"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_total_active_students(None)
