import pytest
from loans import process_repayment


def test_loan_not_found():
    loans = {}
    success, message = process_repayment(loans, "loan_1", 100)
    assert success is False
    assert message == "Loan not found"


def test_loan_already_closed():
    loans = {
        "loan_1": {
            "status": "closed",
            "outstanding": 0,
            "payments": []
        }
    }
    success, message = process_repayment(loans, "loan_1", 50)
    assert success is False
    assert message == "Loan already closed"


@pytest.mark.parametrize("invalid_amount", [0, -10, -0.01])
def test_invalid_repayment_amount(invalid_amount):
    loans = {
        "loan_1": {
            "status": "active",
            "outstanding": 500,
            "payments": []
        }
    }
    success, message = process_repayment(loans, "loan_1", invalid_amount)
    assert success is False
    assert message == "Invalid repayment amount"
    assert loans["loan_1"]["outstanding"] == 500
    assert loans["loan_1"]["payments"] == []


def test_partial_repayment():
    loans = {
        "loan_1": {
            "status": "active",
            "outstanding": 1000,
            "payments": []
        }
    }
    success, message = process_repayment(loans, "loan_1", 300)
    assert success is True
    assert message == "Repayment recorded"
    assert loans["loan_1"]["outstanding"] == 700
    assert loans["loan_1"]["status"] == "active"
    assert loans["loan_1"]["payments"] == [300]


def test_exact_full_repayment():
    loans = {
        "loan_1": {
            "status": "active",
            "outstanding": 500,
            "payments": [100]
        }
    }
    success, message = process_repayment(loans, "loan_1", 500)
    assert success is True
    assert message == "Repayment recorded"
    assert loans["loan_1"]["outstanding"] == 0
    assert loans["loan_1"]["status"] == "closed"
    assert loans["loan_1"]["payments"] == [100, 500]


def test_overpayment():
    loans = {
        "loan_1": {
            "status": "active",
            "outstanding": 200,
            "payments": []
        }
    }
    success, message = process_repayment(loans, "loan_1", 250)
    assert success is True
    assert message == "Repayment recorded"
    assert loans["loan_1"]["outstanding"] == 0
    assert loans["loan_1"]["status"] == "closed"
    assert loans["loan_1"]["payments"] == [250]
