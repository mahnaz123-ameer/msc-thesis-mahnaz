import pytest
from fees import get_total_collected


@pytest.fixture
def payments():
    return {
        "S1": {"Fall2024": 50000, "Spring2025": 45000},
        "S2": {"Fall2024": 30000},
        "S3": {"Spring2025": 60000},
        "S4": {},
    }


def test_total_for_semester(payments):
    assert get_total_collected(payments, "Fall2024") == 80000


def test_total_for_other_semester(payments):
    assert get_total_collected(payments, "Spring2025") == 105000


def test_semester_with_no_payments(payments):
    assert get_total_collected(payments, "Fall2030") == 0


def test_empty_payments_returns_zero():
    assert get_total_collected({}, "Fall2024") == 0


def test_single_student():
    assert get_total_collected({"S1": {"F": 1234}}, "F") == 1234


def test_float_amounts():
    payments = {"S1": {"F": 100.25}, "S2": {"F": 200.50}}
    assert get_total_collected(payments, "F") == pytest.approx(300.75)


def test_zero_payments_counted():
    payments = {"S1": {"F": 0}, "S2": {"F": 0}}
    assert get_total_collected(payments, "F") == 0


def test_does_not_modify_payments(payments):
    get_total_collected(payments, "Fall2024")
    assert payments["S2"] == {"Fall2024": 30000}
    assert payments["S4"] == {}


def test_none_semester_returns_zero(payments):
    assert get_total_collected(payments, None) == 0


def test_invalid_student_payment_type_raises():
    with pytest.raises(AttributeError):
        get_total_collected({"S1": [100, 200]}, "F")


def test_none_payments_raises():
    with pytest.raises(AttributeError):
        get_total_collected(None, "F")
