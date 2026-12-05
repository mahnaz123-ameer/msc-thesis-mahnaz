import pytest
from delivery import get_failed_deliveries


def test_returns_only_failed():
    deliveries = {
        "D1": {"status": "failed"},
        "D2": {"status": "delivered"},
        "D3": {"status": "failed"},
    }
    result = get_failed_deliveries(deliveries)
    assert set(result) == {"D1", "D3"}


def test_values_preserved():
    rec = {"status": "failed", "order_id": "O1"}
    result = get_failed_deliveries({"D1": rec})
    assert result["D1"] is rec


def test_no_failed_returns_empty():
    deliveries = {"D1": {"status": "delivered"}, "D2": {"status": "in_transit"}}
    assert get_failed_deliveries(deliveries) == {}


def test_empty_input():
    assert get_failed_deliveries({}) == {}


def test_all_failed():
    deliveries = {"D1": {"status": "failed"}, "D2": {"status": "failed"}}
    assert get_failed_deliveries(deliveries) == deliveries


def test_returns_new_dict():
    deliveries = {"D1": {"status": "failed"}}
    result = get_failed_deliveries(deliveries)
    assert result is not deliveries


def test_case_sensitive_status():
    deliveries = {"D1": {"status": "FAILED"}, "D2": {"status": "Failed"}}
    assert get_failed_deliveries(deliveries) == {}


def test_input_not_mutated():
    deliveries = {"D1": {"status": "failed"}, "D2": {"status": "delivered"}}
    get_failed_deliveries(deliveries)
    assert len(deliveries) == 2


def test_missing_status_raises_keyerror():
    with pytest.raises(KeyError):
        get_failed_deliveries({"D1": {"order_id": "O1"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_failed_deliveries(None)
