import datetime
import pytest
from delivery import calculate_delivery_sla_breach


def _deliveries():
    return {
        "D1": {"status": "in_transit", "expected_date": "2024-01-05"},
        "D2": {"status": "delivered", "expected_date": "2024-01-01"},
        "D3": {"status": "returned", "expected_date": "2024-01-01"},
        "D4": {"status": "dispatched", "expected_date": "2024-01-20"},
        "D5": {"status": "pending"},
        "D6": {"status": "pending", "expected_date": None},
        "D7": {"status": "out_for_delivery", "expected_date": "2024-01-10"},
    }


def test_breached_deliveries():
    assert set(calculate_delivery_sla_breach(_deliveries(), "2024-01-10")) == {"D1"}


def test_expected_equal_today_not_breached():
    deliveries = {"D1": {"status": "in_transit", "expected_date": "2024-01-10"}}
    assert calculate_delivery_sla_breach(deliveries, "2024-01-10") == {}


def test_delivered_and_returned_excluded():
    result = calculate_delivery_sla_breach(_deliveries(), "2030-01-01")
    assert "D2" not in result
    assert "D3" not in result


def test_missing_or_none_expected_date_excluded():
    result = calculate_delivery_sla_breach(_deliveries(), "2030-01-01")
    assert "D5" not in result
    assert "D6" not in result


def test_far_future_today():
    assert set(calculate_delivery_sla_breach(_deliveries(), "2030-01-01")) == {"D1", "D4", "D7"}


def test_early_today_none_breached():
    assert calculate_delivery_sla_breach(_deliveries(), "2023-01-01") == {}


def test_empty_deliveries():
    assert calculate_delivery_sla_breach({}, "2024-01-01") == {}


def test_works_with_date_objects():
    deliveries = {
        "D1": {"status": "in_transit", "expected_date": datetime.date(2024, 1, 1)},
        "D2": {"status": "in_transit", "expected_date": datetime.date(2024, 2, 1)},
    }
    assert set(calculate_delivery_sla_breach(deliveries, datetime.date(2024, 1, 15))) == {"D1"}


def test_returns_same_objects():
    deliveries = _deliveries()
    assert calculate_delivery_sla_breach(deliveries, "2024-01-10")["D1"] is deliveries["D1"]


def test_empty_string_expected_date_skipped():
    deliveries = {"D1": {"status": "pending", "expected_date": ""}}
    assert calculate_delivery_sla_breach(deliveries, "2024-01-10") == {}


def test_missing_status_raises():
    with pytest.raises(KeyError):
        calculate_delivery_sla_breach({"D1": {"expected_date": "2024-01-01"}}, "2024-02-01")


def test_mismatched_types_raise():
    deliveries = {"D1": {"status": "pending", "expected_date": "2024-01-01"}}
    with pytest.raises(TypeError):
        calculate_delivery_sla_breach(deliveries, datetime.date(2024, 2, 1))


def test_none_deliveries_raises():
    with pytest.raises(AttributeError):
        calculate_delivery_sla_breach(None, "2024-01-01")
