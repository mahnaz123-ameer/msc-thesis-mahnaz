import pytest
from staff import get_department_payroll


@pytest.fixture
def fake_gross(monkeypatch):
    """Replace calculate_gross_salary with a predictable stand-in (gross = basic * 1.5)."""
    def _fake(basic_salary):
        if basic_salary is None or basic_salary <= 0:
            return None
        return basic_salary * 1.5
    monkeypatch.setitem(get_department_payroll.__globals__, "calculate_gross_salary", _fake)
    return _fake


def make_staff():
    return {
        "S1": {"department": "CS", "active": True, "basic_salary": 1000},
        "S2": {"department": "CS", "active": True, "basic_salary": 2000},
        "S3": {"department": "CS", "active": False, "basic_salary": 5000},
        "S4": {"department": "Math", "active": True, "basic_salary": 3000},
    }


def test_payroll_sums_active_staff_in_department(fake_gross):
    assert get_department_payroll(make_staff(), "CS") == 4500.0


def test_payroll_other_department(fake_gross):
    assert get_department_payroll(make_staff(), "Math") == 4500.0


def test_payroll_excludes_inactive_staff(fake_gross):
    staff = {"S1": {"department": "CS", "active": False, "basic_salary": 1000}}
    assert get_department_payroll(staff, "CS") == 0


def test_payroll_unknown_department_returns_zero(fake_gross):
    assert get_department_payroll(make_staff(), "Physics") == 0


def test_payroll_empty_staff_returns_zero(fake_gross):
    assert get_department_payroll({}, "CS") == 0


def test_payroll_skips_falsy_gross(fake_gross):
    staff = {
        "S1": {"department": "CS", "active": True, "basic_salary": 0},
        "S2": {"department": "CS", "active": True, "basic_salary": 1000},
    }
    assert get_department_payroll(staff, "CS") == 1500.0


def test_payroll_is_rounded_to_two_decimals(monkeypatch):
    monkeypatch.setitem(get_department_payroll.__globals__, "calculate_gross_salary",
                        lambda b: b / 3)
    staff = {"S1": {"department": "CS", "active": True, "basic_salary": 100}}
    assert get_department_payroll(staff, "CS") == 33.33


def test_payroll_department_match_is_case_sensitive(fake_gross):
    assert get_department_payroll(make_staff(), "cs") == 0


def test_payroll_does_not_mutate_input(fake_gross):
    staff = make_staff()
    snapshot = {k: dict(v) for k, v in staff.items()}
    get_department_payroll(staff, "CS")
    assert staff == snapshot


def test_payroll_with_real_gross_salary_is_non_negative_number():
    result = get_department_payroll(make_staff(), "CS")
    assert isinstance(result, (int, float))
    assert result >= 0


def test_payroll_missing_department_key_raises(fake_gross):
    staff = {"S1": {"active": True, "basic_salary": 1000}}
    with pytest.raises(KeyError):
        get_department_payroll(staff, "CS")


def test_payroll_none_staff_raises(fake_gross):
    with pytest.raises(AttributeError):
        get_department_payroll(None, "CS")
