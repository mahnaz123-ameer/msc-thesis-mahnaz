import pytest
from loans import process_repayment


def make_loans():
    return {
        "L1": {"outstanding": 1000, "status": "active", "payments": []},
        "L2": {"outstanding": 0, "status": "closed", "payments": [500]},
    }


def test_partial_repayment():
    loans = make_loans()
    assert process_repayment(loans, "L1", 300) == (True, "Repayment recorded")
    assert loans["L1"]["outstanding"] == 700
    assert loans["L1"]["payments"] == [300]
    assert loans["L1"]["status"] == "active"


def test_multiple_repayments_recorded():
    loans = make_loans()
    process_repayment(loans, "L1", 100)
    process_repayment(loans, "L1", 200)
    assert loans["L1"]["payments"] == [100, 200]
    assert loans["L1"]["outstanding"] == 700


def test_exact_full_repayment_closes_loan():
    loans = make_loans()
    ok, _ = process_repayment(loans, "L1", 1000)
    assert ok is True
    assert loans["L1"]["outstanding"] == 0
    assert loans["L1"]["status"] == "closed"


def test_overpayment_clamps_outstanding_to_zero():
    loans = make_loans()
    ok, _ = process_repayment(loans, "L1", 1500)
    assert ok is True
    assert loans["L1"]["outstanding"] == 0
    assert loans["L1"]["status"] == "closed"
    assert loans["L1"]["payments"] == [1500]


def test_float_repayment():
    loans = make_loans()
    process_repayment(loans, "L1", 0.5)
    assert loans["L1"]["outstanding"] == pytest.approx(999.5)


def test_loan_not_found():
    loans = make_loans()
    assert process_repayment(loans, "X", 100) == (False, "Loan not found")


def test_closed_loan_rejected():
    loans = make_loans()
    assert process_repayment(loans, "L2", 100) == (False, "Loan already closed")
    assert loans["L2"]["payments"] == [500]


def test_payment_after_closing_rejected():
    loans = make_loans()
    process_repayment(loans, "L1", 1000)
    assert process_repayment(loans, "L1", 10) == (False, "Loan already closed")


def test_zero_amount_rejected():
    loans = make_loans()
    assert process_repayment(loans, "L1", 0) == (False, "Invalid repayment amount")
    assert loans["L1"]["outstanding"] == 1000
    assert loans["L1"]["payments"] == []


def test_negative_amount_rejected():
    loans = make_loans()
    assert process_repayment(loans, "L1", -50) == (False, "Invalid repayment amount")
    assert loans["L1"]["outstanding"] == 1000


def test_empty_loans():
    assert process_repayment({}, "L1", 100) == (False, "Loan not found")


def test_none_amount_raises():
    with pytest.raises(TypeError):
        process_repayment(make_loans(), "L1", None)


def test_string_amount_raises():
    with pytest.raises(TypeError):
        process_repayment(make_loans(), "L1", "100")
