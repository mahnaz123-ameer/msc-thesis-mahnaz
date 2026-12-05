import pytest

from mobile_banking import request_money


def test_successful_request_return_value():
    requests = {}
    assert request_money(requests, "W1", "W2", 500) == (True, "Money request sent for 500")


def test_request_stored_with_correct_fields():
    requests = {}
    request_money(requests, "W1", "W2", 500, note="Dinner")
    assert requests == {
        "REQ-W1-W2-500": {
            "from": "W1",
            "to": "W2",
            "amount": 500,
            "note": "Dinner",
            "status": "pending",
        }
    }


def test_default_note_is_empty():
    requests = {}
    request_money(requests, "A", "B", 10)
    assert requests["REQ-A-B-10"]["note"] == ""


def test_float_amount():
    requests = {}
    ok, msg = request_money(requests, "A", "B", 12.5)
    assert ok is True
    assert msg == "Money request sent for 12.5"
    assert "REQ-A-B-12.5" in requests


def test_multiple_distinct_requests():
    requests = {}
    request_money(requests, "A", "B", 10)
    request_money(requests, "A", "C", 10)
    request_money(requests, "A", "B", 20)
    assert len(requests) == 3


def test_duplicate_request_overwrites():
    requests = {}
    request_money(requests, "A", "B", 10, note="first")
    request_money(requests, "A", "B", 10, note="second")
    assert len(requests) == 1
    assert requests["REQ-A-B-10"]["note"] == "second"


def test_existing_requests_preserved():
    requests = {"OLD": {"status": "done"}}
    request_money(requests, "A", "B", 5)
    assert requests["OLD"] == {"status": "done"}


def test_request_to_self_allowed():
    requests = {}
    assert request_money(requests, "A", "A", 5)[0] is True


def test_zero_amount_rejected():
    requests = {}
    assert request_money(requests, "A", "B", 0) == (False, "Invalid amount")
    assert requests == {}


def test_negative_amount_rejected():
    requests = {}
    assert request_money(requests, "A", "B", -100) == (False, "Invalid amount")
    assert requests == {}


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        request_money({}, "A", "B", None)


def test_requests_none_raises_type_error():
    with pytest.raises(TypeError):
        request_money(None, "A", "B", 10)
