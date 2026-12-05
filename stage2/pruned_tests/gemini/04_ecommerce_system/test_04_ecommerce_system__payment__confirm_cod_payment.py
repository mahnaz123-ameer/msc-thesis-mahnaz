import pytest
from payment import confirm_cod_payment


def test_confirm_pending_cod_payment_success():
    payments = {
        "pay_1": {"method": "cod", "status": "pending", "amount": 50.0}
    }

    success, message = confirm_cod_payment(payments, "pay_1")

    assert success is True
    assert message == "COD payment confirmed"
    assert payments["pay_1"]["status"] == "completed"
    assert payments["pay_1"]["amount"] == 50.0


def test_confirm_cod_payment_does_not_affect_other_payments():
    payments = {
        "pay_1": {"method": "cod", "status": "pending"},
        "pay_2": {"method": "cod", "status": "pending"},
        "pay_3": {"method": "card", "status": "completed"},
    }

    success, message = confirm_cod_payment(payments, "pay_1")

    assert (success, message) == (True, "COD payment confirmed")
    assert payments["pay_1"]["status"] == "completed"
    assert payments["pay_2"]["status"] == "pending"
    assert payments["pay_3"]["status"] == "completed"


def test_confirm_cod_payment_with_integer_payment_id():
    payments = {101: {"method": "cod", "status": "awaiting_delivery"}}

    success, message = confirm_cod_payment(payments, 101)

    assert (success, message) == (True, "COD payment confirmed")
    assert payments[101]["status"] == "completed"


def test_confirm_cod_payment_with_empty_string_key():
    payments = {"": {"method": "cod", "status": "pending"}}

    success, message = confirm_cod_payment(payments, "")

    assert (success, message) == (True, "COD payment confirmed")
    assert payments[""]["status"] == "completed"


def test_confirm_cod_payment_payment_not_found():
    payments = {"pay_1": {"method": "cod", "status": "pending"}}

    success, message = confirm_cod_payment(payments, "missing_id")

    assert (success, message) == (False, "Payment not found")
    assert payments["pay_1"]["status"] == "pending"


def test_confirm_cod_payment_empty_payments_dict():
    payments = {}

    success, message = confirm_cod_payment(payments, "pay_1")

    assert (success, message) == (False, "Payment not found")


def test_confirm_cod_payment_none_payment_id_not_found():
    payments = {"pay_1": {"method": "cod", "status": "pending"}}

    success, message = confirm_cod_payment(payments, None)

    assert (success, message) == (False, "Payment not found")


def test_confirm_cod_payment_not_cod_method():
    payments = {"pay_1": {"method": "card", "status": "pending"}}

    success, message = confirm_cod_payment(payments, "pay_1")

    assert (success, message) == (False, "Not a COD payment")
    assert payments["pay_1"]["status"] == "pending"


def test_confirm_cod_payment_method_is_case_sensitive():
    payments = {"pay_1": {"method": "COD", "status": "pending"}}

    success, message = confirm_cod_payment(payments, "pay_1")

    assert (success, message) == (False, "Not a COD payment")
    assert payments["pay_1"]["status"] == "pending"


def test_confirm_cod_payment_non_cod_completed_checks_method_first():
    payments = {"pay_1": {"method": "paypal", "status": "completed"}}

    success, message = confirm_cod_payment(payments, "pay_1")

    assert (success, message) == (False, "Not a COD payment")


def test_confirm_cod_payment_already_confirmed():
    payments = {"pay_1": {"method": "cod", "status": "completed"}}

    success, message = confirm_cod_payment(payments, "pay_1")

    assert (success, message) == (False, "Already confirmed")
    assert payments["pay_1"]["status"] == "completed"


def test_confirm_cod_payment_called_twice():
    payments = {"pay_1": {"method": "cod", "status": "pending"}}

    first_result = confirm_cod_payment(payments, "pay_1")
    second_result = confirm_cod_payment(payments, "pay_1")

    assert first_result == (True, "COD payment confirmed")
    assert second_result == (False, "Already confirmed")
    assert payments["pay_1"]["status"] == "completed"


def test_confirm_cod_payment_status_is_case_sensitive():
    payments = {"pay_1": {"method": "cod", "status": "Completed"}}

    success, message = confirm_cod_payment(payments, "pay_1")

    assert (success, message) == (True, "COD payment confirmed")
    assert payments["pay_1"]["status"] == "completed"


def test_confirm_cod_payment_none_payments_raises_type_error():
    with pytest.raises(TypeError):
        confirm_cod_payment(None, "pay_1")


def test_confirm_cod_payment_unhashable_payment_id_raises_type_error():
    payments = {"pay_1": {"method": "cod", "status": "pending"}}

    with pytest.raises(TypeError):
        confirm_cod_payment(payments, ["pay_1"])


def test_confirm_cod_payment_missing_method_key_raises_key_error():
    payments = {"pay_1": {"status": "pending"}}

    with pytest.raises(KeyError):
        confirm_cod_payment(payments, "pay_1")


def test_confirm_cod_payment_missing_status_key_raises_key_error():
    payments = {"pay_1": {"method": "cod"}}

    with pytest.raises(KeyError):
        confirm_cod_payment(payments, "pay_1")


def test_confirm_cod_payment_invalid_entry_type_raises_type_error():
    payments = {"pay_1": None}

    with pytest.raises(TypeError):
        confirm_cod_payment(payments, "pay_1")
