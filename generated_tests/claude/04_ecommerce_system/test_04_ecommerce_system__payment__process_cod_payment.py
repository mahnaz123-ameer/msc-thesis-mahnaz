import pytest
from payment import process_cod_payment


def test_register_cod():
    payments = {}
    assert process_cod_payment(payments, "pay1", "o1", 750) == (True, "COD registered")
    assert payments["pay1"] == {
        "order_id": "o1",
        "amount": 750,
        "method": "cod",
        "status": "pending",
    }


def test_small_amount():
    assert process_cod_payment({}, "pay1", "o1", 0.01) == (True, "COD registered")


def test_duplicate_id():
    payments = {"pay1": {"status": "completed"}}
    assert process_cod_payment(payments, "pay1", "o2", 100) == (False, "Payment ID already exists")
    assert payments["pay1"] == {"status": "completed"}


def test_zero_amount():
    payments = {}
    assert process_cod_payment(payments, "pay1", "o1", 0) == (False, "Invalid amount")
    assert payments == {}


def test_negative_amount():
    assert process_cod_payment({}, "pay1", "o1", -50) == (False, "Invalid amount")


def test_duplicate_checked_before_amount():
    assert process_cod_payment({"pay1": {}}, "pay1", "o1", -1) == (False, "Payment ID already exists")


def test_multiple_registrations():
    payments = {}
    process_cod_payment(payments, "pay1", "o1", 10)
    process_cod_payment(payments, "pay2", "o2", 20)
    assert len(payments) == 2


def test_non_numeric_amount_raises():
    with pytest.raises(TypeError):
        process_cod_payment({}, "pay1", "o1", "100")
