import pytest
from staff import calculate_workload


@pytest.fixture
def credits():
    return {"CS101": 3, "CS102": 4, "MATH201": 3, "LAB1": 1}


def test_total_workload(credits):
    assert calculate_workload(["CS101", "CS102"], credits) == 7


def test_single_course(credits):
    assert calculate_workload(["LAB1"], credits) == 1


def test_all_courses(credits):
    assert calculate_workload(list(credits), credits) == 11


def test_unknown_course_counts_zero(credits):
    assert calculate_workload(["CS101", "UNKNOWN"], credits) == 3


def test_only_unknown_courses(credits):
    assert calculate_workload(["X", "Y"], credits) == 0


def test_duplicate_courses_counted_twice(credits):
    assert calculate_workload(["CS101", "CS101"], credits) == 6


def test_empty_courses_returns_zero(credits):
    assert calculate_workload([], credits) == 0


def test_none_courses_returns_zero(credits):
    assert calculate_workload(None, credits) == 0


def test_empty_courses_with_none_credits():
    assert calculate_workload([], None) == 0


def test_empty_credit_map():
    assert calculate_workload(["CS101"], {}) == 0


def test_float_credit_hours():
    assert calculate_workload(["A", "B"], {"A": 1.5, "B": 2.5}) == 4.0


def test_none_credit_map_raises():
    with pytest.raises(AttributeError):
        calculate_workload(["CS101"], None)


def test_list_credit_map_raises():
    with pytest.raises(AttributeError):
        calculate_workload(["CS101"], [3, 4])
