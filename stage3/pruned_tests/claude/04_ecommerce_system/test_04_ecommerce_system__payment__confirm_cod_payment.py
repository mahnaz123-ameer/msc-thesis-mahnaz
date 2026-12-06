import pytest
from payment import confirm_cod_payment


def test_confirm_pending_cod():
    payments = {"pay1": {"method": "cod", "status": "pending"}}
    assert confirm_cod_payment(payments, "pay1") == (True, "COD payment confirmed")
    assert payments["pay1"]["status"] == "completed"


def test_payment_not_found():
    assert confirm_cod_payment({}, "pay1") == (False, "Payment not found")


def test_non_cod_payment():
    payments = {"pay1": {"method": "card", "status": "pending"}}
    assert confirm_cod_payment(payments, "pay1") == (False, "Not a COD payment")
    assert payments["pay1"]["status"] == "pending"


def test_already_confirmed():
    payments = {"pay1": {"method": "cod", "status": "completed"}}
    assert confirm_cod_payment(payments, "pay1") == (False, "Already confirmed")


def test_confirm_twice():
    payments = {"pay1": {"method": "cod", "status": "pending"}}
    confirm_cod_payment(payments, "pay1")
    assert confirm_cod_payment(payments, "pay1") == (False, "Already confirmed")


def test_failed_cod_can_be_confirmed():
    payments = {"pay1": {"method": "cod", "status": "failed"}}
    assert confirm_cod_payment(payments, "pay1")[0] is True


def test_method_case_sensitive():
    payments = {"pay1": {"method": "COD", "status": "pending"}}
    assert confirm_cod_payment(payments, "pay1") == (False, "Not a COD payment")


def test_other_payments_untouched():
    payments = {
        "pay1": {"method": "cod", "status": "pending"},
        "pay2": {"method": "cod", "status": "pending"},
    }
    confirm_cod_payment(payments, "pay1")
    assert payments["pay2"]["status"] == "pending"


def test_missing_method_raises():
    with pytest.raises(KeyError):
        confirm_cod_payment({"pay1": {"status": "pending"}}, "pay1")
