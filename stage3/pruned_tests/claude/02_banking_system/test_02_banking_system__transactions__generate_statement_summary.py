import pytest

import transactions
from transactions import generate_statement_summary


@pytest.fixture
def history():
    return {
        "ACC001": [
            {"type": "credit", "amount": 1000},
            {"type": "debit", "amount": 300},
            {"type": "credit", "amount": 500},
            {"type": "debit", "amount": 200},
        ],
        "ACC002": [],
    }


def test_summary_keys(history):
    summary = generate_statement_summary(history, "ACC001")
    assert set(summary) == {"total_credits", "total_debits", "net_flow", "transaction_count"}


def test_summary_values(history):
    summary = generate_statement_summary(history, "ACC001")
    assert summary["total_credits"] == 1500
    assert summary["total_debits"] == 500
    assert summary["net_flow"] == 1000
    assert summary["transaction_count"] == 4


def test_empty_history_for_account(history):
    summary = generate_statement_summary(history, "ACC002")
    assert summary == {
        "total_credits": 0,
        "total_debits": 0,
        "net_flow": 0,
        "transaction_count": 0,
    }


def test_unknown_account(history):
    summary = generate_statement_summary(history, "NOPE")
    assert summary["transaction_count"] == 0
    assert summary["net_flow"] == 0


def test_empty_history_dict():
    summary = generate_statement_summary({}, "ACC001")
    assert summary["total_credits"] == 0
    assert summary["total_debits"] == 0


def test_with_stubbed_helpers(monkeypatch):
    monkeypatch.setattr(transactions, "calculate_total_credits", lambda h, a: 100.555)
    monkeypatch.setattr(transactions, "calculate_total_debits", lambda h, a: 50.0)
    monkeypatch.setattr(transactions, "get_transaction_count", lambda h, a: 7)
    assert generate_statement_summary({}, "X") == {
        "total_credits": 100.555,
        "total_debits": 50.0,
        "net_flow": round(100.555 - 50.0, 2),
        "transaction_count": 7,
    }


def test_negative_net_flow(monkeypatch):
    monkeypatch.setattr(transactions, "calculate_total_credits", lambda h, a: 100)
    monkeypatch.setattr(transactions, "calculate_total_debits", lambda h, a: 250)
    monkeypatch.setattr(transactions, "get_transaction_count", lambda h, a: 3)
    assert generate_statement_summary({}, "X")["net_flow"] == -150


def test_net_flow_rounded(monkeypatch):
    monkeypatch.setattr(transactions, "calculate_total_credits", lambda h, a: 0.3)
    monkeypatch.setattr(transactions, "calculate_total_debits", lambda h, a: 0.1)
    monkeypatch.setattr(transactions, "get_transaction_count", lambda h, a: 2)
    assert generate_statement_summary({}, "X")["net_flow"] == 0.2


def test_helpers_receive_same_arguments(monkeypatch):
    calls = []

    def recorder(name, value):
        def f(h, a):
            calls.append((name, h, a))
            return value
        return f

    hist = {"A": []}
    monkeypatch.setattr(transactions, "calculate_total_credits", recorder("c", 0))
    monkeypatch.setattr(transactions, "calculate_total_debits", recorder("d", 0))
    monkeypatch.setattr(transactions, "get_transaction_count", recorder("n", 0))
    generate_statement_summary(hist, "A")
    assert [c[0] for c in calls] == ["c", "d", "n"]
    assert all(c[1] is hist and c[2] == "A" for c in calls)


def test_helper_returning_none_raises_type_error(monkeypatch):
    monkeypatch.setattr(transactions, "calculate_total_credits", lambda h, a: None)
    monkeypatch.setattr(transactions, "calculate_total_debits", lambda h, a: 10)
    monkeypatch.setattr(transactions, "get_transaction_count", lambda h, a: 1)
    with pytest.raises(TypeError):
        generate_statement_summary({}, "X")


def test_history_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        generate_statement_summary(None, "A")
