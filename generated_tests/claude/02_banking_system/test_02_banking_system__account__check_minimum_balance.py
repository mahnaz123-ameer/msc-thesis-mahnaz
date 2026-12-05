import pytest
from account import check_minimum_balance


def acc(type_, balance):
    return {"type": type_, "balance": balance}


def test_missing_account_returns_false():
    assert check_minimum_balance({}, "A1") is False


def test_missing_account_among_others_returns_false():
    assert check_minimum_balance({"A1": acc("savings", 1000)}, "A2") is False


@pytest.mark.parametrize("type_, minimum", [
    ("savings", 500), ("current", 1000), ("fixed_deposit", 5000), ("student", 0),
])
def test_exactly_at_minimum_is_ok(type_, minimum):
    assert check_minimum_balance({"A1": acc(type_, minimum)}, "A1") is True


@pytest.mark.parametrize("type_, minimum", [
    ("savings", 500), ("current", 1000), ("fixed_deposit", 5000),
])
def test_just_below_minimum_fails(type_, minimum):
    assert check_minimum_balance({"A1": acc(type_, minimum - 0.01)}, "A1") is False


@pytest.mark.parametrize("type_, minimum", [
    ("savings", 500), ("current", 1000), ("fixed_deposit", 5000), ("student", 0),
])
def test_above_minimum_is_ok(type_, minimum):
    assert check_minimum_balance({"A1": acc(type_, minimum + 1)}, "A1") is True


def test_student_zero_balance_is_ok():
    assert check_minimum_balance({"A1": acc("student", 0)}, "A1") is True


def test_student_negative_balance_fails():
    assert check_minimum_balance({"A1": acc("student", -1)}, "A1") is False


def test_unknown_type_defaults_to_zero_minimum():
    assert check_minimum_balance({"A1": acc("premium", 0)}, "A1") is True


def test_unknown_type_negative_balance_fails():
    assert check_minimum_balance({"A1": acc("premium", -5)}, "A1") is False


def test_type_is_case_sensitive():
    # "Savings" is not a known type, so the 0 default applies
    assert check_minimum_balance({"A1": acc("Savings", 100)}, "A1") is True


def test_large_balance_ok():
    assert check_minimum_balance({"A1": acc("fixed_deposit", 10**9)}, "A1") is True


def test_does_not_modify_accounts():
    accounts = {"A1": acc("savings", 600)}
    before = {"A1": dict(accounts["A1"])}
    check_minimum_balance(accounts, "A1")
    assert accounts == before


def test_checks_only_requested_account():
    accounts = {"A1": acc("savings", 100), "A2": acc("savings", 900)}
    assert check_minimum_balance(accounts, "A2") is True
    assert check_minimum_balance(accounts, "A1") is False


def test_missing_balance_key_raises():
    with pytest.raises(KeyError):
        check_minimum_balance({"A1": {"type": "savings"}}, "A1")


def test_missing_type_key_raises():
    with pytest.raises(KeyError):
        check_minimum_balance({"A1": {"balance": 1000}}, "A1")


def test_non_numeric_balance_raises():
    with pytest.raises(TypeError):
        check_minimum_balance({"A1": acc("savings", "1000")}, "A1")


def test_none_accounts_raises():
    with pytest.raises(TypeError):
        check_minimum_balance(None, "A1")
