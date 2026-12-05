import pytest

from fees import get_total_collected


def test_get_total_collected_multiple_students():
    payments = {
        "s1": {"fall": 1000, "spring": 1200},
        "s2": {"fall": 800},
        "s3": {"spring": 900},
    }
    assert get_total_collected(payments, "fall") == 1800


def test_get_total_collected_single_student():
    payments = {"s1": {"fall": 1500}}
    assert get_total_collected(payments, "fall") == 1500


def test_get_total_collected_all_students_have_semester():
    payments = {
        "s1": {"fall": 500},
        "s2": {"fall": 700},
        "s3": {"fall": 300},
    }
    assert get_total_collected(payments, "fall") == 1500


def test_get_total_collected_empty_payments():
    assert get_total_collected({}, "fall") == 0


def test_get_total_collected_semester_missing_for_all_students():
    payments = {
        "s1": {"spring": 1200},
        "s2": {"spring": 900},
    }
    assert get_total_collected(payments, "fall") == 0


def test_get_total_collected_some_students_missing_semester():
    payments = {
        "s1": {"fall": 1000, "spring": 1200},
        "s2": {"spring": 800},
        "s3": {"fall": 400},
    }
    assert get_total_collected(payments, "spring") == 2000


def test_get_total_collected_empty_student_payments():
    payments = {
        "s1": {},
        "s2": {"fall": 400},
    }
    assert get_total_collected(payments, "fall") == 400


def test_get_total_collected_zero_amounts():
    payments = {
        "s1": {"fall": 0},
        "s2": {"fall": 500},
        "s3": {"fall": 0},
    }
    assert get_total_collected(payments, "fall") == 500


def test_get_total_collected_float_amounts():
    payments = {
        "s1": {"fall": 100.5},
        "s2": {"fall": 200.25},
        "s3": {"fall": 49.25},
    }
    assert get_total_collected(payments, "fall") == pytest.approx(350.0)


def test_get_total_collected_negative_amounts():
    payments = {
        "s1": {"fall": 500},
        "s2": {"fall": -100},
    }
    assert get_total_collected(payments, "fall") == 400


def test_get_total_collected_non_string_semester_key():
    payments = {
        "s1": {2024: 500},
        "s2": {2024: 300},
        "s3": {2023: 200},
    }
    assert get_total_collected(payments, 2024) == 800


def test_get_total_collected_does_not_modify_input():
    payments = {
        "s1": {"fall": 100, "spring": 200},
        "s2": {"fall": 300},
    }
    original = {
        "s1": {"fall": 100, "spring": 200},
        "s2": {"fall": 300},
    }
    result = get_total_collected(payments, "fall")
    assert result == 400
    assert payments == original


def test_get_total_collected_none_payments_raises():
    with pytest.raises(AttributeError):
        get_total_collected(None, "fall")


def test_get_total_collected_non_mapping_payments_raises():
    with pytest.raises(AttributeError):
        get_total_collected([{"fall": 100}], "fall")


def test_get_total_collected_none_student_payments_raises():
    payments = {
        "s1": None,
        "s2": {"fall": 100},
    }
    with pytest.raises(AttributeError):
        get_total_collected(payments, "fall")


def test_get_total_collected_non_numeric_amount_raises():
    payments = {
        "s1": {"fall": "100"},
        "s2": {"fall": 200},
    }
    with pytest.raises(TypeError):
        get_total_collected(payments, "fall")


def test_get_total_collected_none_amount_raises():
    payments = {
        "s1": {"fall": None},
        "s2": {"fall": 200},
    }
    with pytest.raises(TypeError):
        get_total_collected(payments, "fall")
