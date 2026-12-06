from mobile_banking import request_money
import pytest


def test_request_money_success_default_note():
    requests = {}
    success, message = request_money(requests, "user1", "user2", 100.0)

    assert success is True
    assert message == "Money request sent for 100.0"
    
    request_id = "REQ-user1-user2-100.0"
    assert request_id in requests
    assert requests[request_id] == {
        "from": "user1",
        "to": "user2",
        "amount": 100.0,
        "note": "",
        "status": "pending",
    }


def test_request_money_success_with_note():
    requests = {}
    note = "Dinner last night"
    success, message = request_money(requests, "userA", "userB", 50, note=note)

    assert success is True
    assert message == "Money request sent for 50"
    
    request_id = "REQ-userA-userB-50"
    assert request_id in requests
    assert requests[request_id]["note"] == note
    assert requests[request_id]["status"] == "pending"


def test_request_money_zero_amount():
    requests = {}
    success, message = request_money(requests, "user1", "user2", 0)

    assert success is False
    assert message == "Invalid amount"
    assert len(requests) == 0


def test_request_money_negative_amount():
    requests = {}
    success, message = request_money(requests, "user1", "user2", -25.5)

    assert success is False
    assert message == "Invalid amount"
    assert len(requests) == 0


def test_request_money_overwrite_existing():
    requests = {}
    # First request
    request_money(requests, "user1", "user2", 100, note="First")
    # Second request with same parameters but different note
    success, message = request_money(requests, "user1", "user2", 100, note="Second")

    assert success is True
    request_id = "REQ-user1-user2-100"
    assert requests[request_id]["note"] == "Second"
    assert len(requests) == 1
