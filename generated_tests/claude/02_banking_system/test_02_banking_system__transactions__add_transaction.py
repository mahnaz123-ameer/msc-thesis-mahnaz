import pytest
from transactions import add_transaction


def test_add_to_new_account():
    h = {}
    assert add_transaction(h, "A1", "deposit", 100, "salary") == (True, "Transaction recorded")
    assert h["A1"] == [{"type": "deposit", "amount": 100, "description": "salary"}]


def test_default_description_empty():
    h = {}
    add_transaction(h, "A1", "withdrawal", 50)
    assert h["A1"][0]["description"] == ""


def test_append_to_existing_account():
    h = {"A1": [{"type": "deposit", "amount": 10, "description": ""}]}
    add_transaction(h, "A1", "withdrawal", 5)
    assert len(h["A1"]) == 2
    assert h["A1"][-1]["amount"] == 5


def test_order_preserved():
    h = {}
    add_transaction(h, "A1", "deposit", 1)
    add_transaction(h, "A1", "deposit", 2)
    add_transaction(h, "A1", "deposit", 3)
    assert [t["amount"] for t in h["A1"]] == [1, 2, 3]


def test_float_amount():
    h = {}
    ok, _ = add_transaction(h, "A1", "deposit", 0.01)
    assert ok is True
    assert h["A1"][0]["amount"] == 0.01


def test_separate_accounts_isolated():
    h = {}
    add_transaction(h, "A1", "deposit", 100)
    add_transaction(h, "A2", "deposit", 200)
    assert len(h["A1"]) == 1 and len(h["A2"]) == 1


def test_zero_amount_rejected_but_account_created():
    h = {}
    assert add_transaction(h, "A1", "deposit", 0) == (False, "Amount must be positive")
    assert h == {"A1": []}


def test_negative_amount_rejected():
    h = {"A1": []}
    assert add_transaction(h, "A1", "deposit", -10) == (False, "Amount must be positive")
    assert h["A1"] == []


def test_any_txn_type_accepted():
    h = {}
    ok, _ = add_transaction(h, "A1", "custom_type", 5)
    assert ok is True
    assert h["A1"][0]["type"] == "custom_type"


def test_none_amount_raises():
    with pytest.raises(TypeError):
        add_transaction({}, "A1", "deposit", None)


def test_string_amount_raises():
    with pytest.raises(TypeError):
        add_transaction({}, "A1", "deposit", "100")


def test_none_history_raises():
    with pytest.raises(TypeError):
        add_transaction(None, "A1", "deposit", 100)
