from datetime import date
import pytest
from delivery import calculate_delivery_sla_breach


def test_single_overdue_delivery():
    deliveries = {
        "D1": {"status": "in_transit", "expected_date": "2026-05-01"},
    }
    result = calculate_delivery_sla_breach(deliveries, "2026-05-10")
    assert result == {
        "D1": {"status": "in_transit", "expected_date": "2026-05-01"},
    }


def test_multiple_deliveries_mixed_statuses_and_dates():
    deliveries = {
        "D1": {"status": "pending", "expected_date": "2026-05-01"},
        "D2": {"status": "in_transit", "expected_date": "2026-05-15"},
        "D3": {"status": "delivered", "expected_date": "2026-05-01"},
        "D4": {"status": "returned", "expected_date": "2026-05-02"},
        "D5": {"status": "out_for_delivery", "expected_date": "2026-05-09"},
    }
    result = calculate_delivery_sla_breach(deliveries, "2026-05-10")
    assert result == {
        "D1": {"status": "pending", "expected_date": "2026-05-01"},
        "D5": {"status": "out_for_delivery", "expected_date": "2026-05-09"},
    }


def test_no_breaches_returns_empty_dict():
    deliveries = {
        "D1": {"status": "delivered", "expected_date": "2026-05-01"},
        "D2": {"status": "returned", "expected_date": "2026-05-02"},
        "D3": {"status": "in_transit", "expected_date": "2026-05-12"},
    }
    assert calculate_delivery_sla_breach(deliveries, "2026-05-10") == {}


def test_date_objects_supported():
    deliveries = {
        "D1": {"status": "shipped", "expected_date": date(2026, 5, 1)},
        "D2": {"status": "shipped", "expected_date": date(2026, 5, 10)},
        "D3": {"status": "shipped", "expected_date": date(2026, 5, 12)},
    }
    result = calculate_delivery_sla_breach(deliveries, date(2026, 5, 10))
    assert result == {
        "D1": {"status": "shipped", "expected_date": date(2026, 5, 1)},
    }


def test_does_not_mutate_input_and_preserves_values():
    deliveries = {
        "D1": {"status": "pending", "expected_date": "2026-05-01", "carrier": "UPS"},
        "D2": {"status": "delivered", "expected_date": "2026-05-01", "carrier": "FedEx"},
    }
    snapshot = {k: dict(v) for k, v in deliveries.items()}
    result = calculate_delivery_sla_breach(deliveries, "2026-05-10")
    assert deliveries == snapshot
    assert result == {"D1": deliveries["D1"]}
    assert result is not deliveries


def test_empty_deliveries():
    assert calculate_delivery_sla_breach({}, "2026-05-10") == {}


def test_expected_date_equal_to_today_not_breached():
    deliveries = {
        "D1": {"status": "in_transit", "expected_date": "2026-05-10"},
    }
    assert calculate_delivery_sla_breach(deliveries, "2026-05-10") == {}


def test_expected_date_one_day_before_today_is_breached():
    deliveries = {
        "D1": {"status": "in_transit", "expected_date": date(2026, 5, 9)},
    }
    result = calculate_delivery_sla_breach(deliveries, date(2026, 5, 10))
    assert result == deliveries


def test_delivered_overdue_not_breached():
    deliveries = {
        "D1": {"status": "delivered", "expected_date": "2020-01-01"},
    }
    assert calculate_delivery_sla_breach(deliveries, "2026-05-10") == {}


def test_returned_overdue_not_breached():
    deliveries = {
        "D1": {"status": "returned", "expected_date": "2020-01-01"},
    }
    assert calculate_delivery_sla_breach(deliveries, "2026-05-10") == {}


def test_missing_expected_date_ignored():
    deliveries = {
        "D1": {"status": "pending"},
    }
    assert calculate_delivery_sla_breach(deliveries, "2026-05-10") == {}


def test_none_expected_date_ignored():
    deliveries = {
        "D1": {"status": "pending", "expected_date": None},
    }
    assert calculate_delivery_sla_breach(deliveries, "2026-05-10") == {}


def test_empty_string_expected_date_ignored():
    deliveries = {
        "D1": {"status": "pending", "expected_date": ""},
    }
    assert calculate_delivery_sla_breach(deliveries, "2026-05-10") == {}


def test_status_case_sensitivity():
    deliveries = {
        "D1": {"status": "Delivered", "expected_date": "2026-05-01"},
        "D2": {"status": "RETURNED", "expected_date": "2026-05-01"},
    }
    result = calculate_delivery_sla_breach(deliveries, "2026-05-10")
    assert result == deliveries


def test_empty_or_none_status_overdue_is_breached():
    deliveries = {
        "D1": {"status": "", "expected_date": "2026-05-01"},
        "D2": {"status": None, "expected_date": "2026-05-01"},
    }
    result = calculate_delivery_sla_breach(deliveries, "2026-05-10")
    assert result == deliveries


def test_deliveries_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_delivery_sla_breach(None, "2026-05-10")


def test_deliveries_not_a_mapping_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_delivery_sla_breach([{"status": "pending", "expected_date": "2026-05-01"}], "2026-05-10")


def test_delivery_missing_status_raises_key_error():
    deliveries = {
        "D1": {"expected_date": "2026-05-01"},
    }
    with pytest.raises(KeyError):
        calculate_delivery_sla_breach(deliveries, "2026-05-10")


def test_delivery_entry_not_subscriptable_raises_type_error():
    deliveries = {
        "D1": None,
    }
    with pytest.raises(TypeError):
        calculate_delivery_sla_breach(deliveries, "2026-05-10")


def test_incomparable_expected_date_and_today_raises_type_error():
    deliveries = {
        "D1": {"status": "pending", "expected_date": "2026-05-01"},
    }
    with pytest.raises(TypeError):
        calculate_delivery_sla_breach(deliveries, date(2026, 5, 10))
