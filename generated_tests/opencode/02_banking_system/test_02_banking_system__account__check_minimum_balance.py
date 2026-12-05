from account import check_minimum_balance


def test_account_not_found_returns_false():
    accounts = {"A1": {"type": "savings", "balance": 1000}}
    assert check_minimum_balance(accounts, "A2") is False


def test_empty_accounts_returns_false():
    assert check_minimum_balance({}, "A1") is False


def test_savings_meets_minimum_balance():
    accounts = {"S1": {"type": "savings", "balance": 500}}
    assert check_minimum_balance(accounts, "S1") is True


def test_savings_above_minimum_balance():
    accounts = {"S1": {"type": "savings", "balance": 1500}}
    assert check_minimum_balance(accounts, "S1") is True


def test_savings_below_minimum_balance():
    accounts = {"S1": {"type": "savings", "balance": 499}}
    assert check_minimum_balance(accounts, "S1") is False


def test_savings_zero_balance_below_minimum():
    accounts = {"S1": {"type": "savings", "balance": 0}}
    assert check_minimum_balance(accounts, "S1") is False


def test_current_meets_minimum_balance():
    accounts = {"C1": {"type": "current", "balance": 1000}}
    assert check_minimum_balance(accounts, "C1") is True


def test_current_above_minimum_balance():
    accounts = {"C1": {"type": "current", "balance": 2500}}
    assert check_minimum_balance(accounts, "C1") is True


def test_current_below_minimum_balance():
    accounts = {"C1": {"type": "current", "balance": 999}}
    assert check_minimum_balance(accounts, "C1") is False


def test_fixed_deposit_meets_minimum_balance():
    accounts = {"F1": {"type": "fixed_deposit", "balance": 5000}}
    assert check_minimum_balance(accounts, "F1") is True


def test_fixed_deposit_above_minimum_balance():
    accounts = {"F1": {"type": "fixed_deposit", "balance": 10000}}
    assert check_minimum_balance(accounts, "F1") is True


def test_fixed_deposit_below_minimum_balance():
    accounts = {"F1": {"type": "fixed_deposit", "balance": 4999}}
    assert check_minimum_balance(accounts, "F1") is False


def test_student_zero_balance_meets_minimum():
    accounts = {"ST1": {"type": "student", "balance": 0}}
    assert check_minimum_balance(accounts, "ST1") is True


def test_student_positive_balance_meets_minimum():
    accounts = {"ST1": {"type": "student", "balance": 100}}
    assert check_minimum_balance(accounts, "ST1") is True


def test_student_negative_balance_below_minimum():
    accounts = {"ST1": {"type": "student", "balance": -1}}
    assert check_minimum_balance(accounts, "ST1") is False


def test_unknown_account_type_defaults_to_zero_minimum():
    accounts = {"X1": {"type": "business", "balance": 0}}
    assert check_minimum_balance(accounts, "X1") is True


def test_unknown_account_type_negative_balance_fails():
    accounts = {"X1": {"type": "business", "balance": -10}}
    assert check_minimum_balance(accounts, "X1") is False


def test_nonexistent_id_with_wrong_type_returns_false():
    accounts = {"1": {"type": "savings", "balance": 1000}}
    assert check_minimum_balance(accounts, 1) is False


def test_multiple_accounts_checks_correct_one():
    accounts = {
        "A1": {"type": "savings", "balance": 100},
        "A2": {"type": "savings", "balance": 600},
        "A3": {"type": "current", "balance": 500},
    }
    assert check_minimum_balance(accounts, "A1") is False
    assert check_minimum_balance(accounts, "A2") is True
    assert check_minimum_balance(accounts, "A3") is False
