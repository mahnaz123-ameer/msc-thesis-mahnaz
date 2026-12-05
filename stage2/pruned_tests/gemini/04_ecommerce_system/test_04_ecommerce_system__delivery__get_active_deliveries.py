import pytest
from delivery import get_active_deliveries


def test_filters_active_deliveries_from_mixed_statuses():
    deliveries = {
        "d1": {"status": "dispatched", "carrier": "UPS"},
        "d2": {"status": "pending", "carrier": "FedEx"},
        "d3": {"status": "in_transit", "carrier": "DHL"},
        "d4": {"status": "delivered", "carrier": "UPS"},
        "d5": {"status": "out_for_delivery", "carrier": "USPS"},
        "d6": {"status": "cancelled", "carrier": "DHL"},
    }

    result = get_active_deliveries(deliveries)

    assert result == {
        "d1": {"status": "dispatched", "carrier": "UPS"},
        "d3": {"status": "in_transit", "carrier": "DHL"},
        "d5": {"status": "out_for_delivery", "carrier": "USPS"},
    }


def test_each_active_status_individually():
    for status in ("dispatched", "in_transit", "out_for_delivery"):
        deliveries = {"d1": {"status": status}}
        assert get_active_deliveries(deliveries) == deliveries


def test_all_deliveries_active_returns_equal_new_dict():
    deliveries = {
        "d1": {"status": "dispatched", "eta": "2026-12-07"},
        "d2": {"status": "in_transit", "eta": "2026-12-08"},
        "d3": {"status": "out_for_delivery", "eta": "2026-12-06"},
    }

    result = get_active_deliveries(deliveries)

    assert result == deliveries
    assert result is not deliveries


def test_no_active_deliveries_returns_empty_dict():
    deliveries = {
        "d1": {"status": "pending"},
        "d2": {"status": "delivered"},
        "d3": {"status": "returned"},
        "d4": {"status": "failed"},
    }

    assert get_active_deliveries(deliveries) == {}


def test_empty_deliveries_returns_empty_dict():
    assert get_active_deliveries({}) == {}


def test_does_not_mutate_input_dict():
    deliveries = {
        "d1": {"status": "dispatched"},
        "d2": {"status": "delivered"},
    }
    snapshot = {k: dict(v) for k, v in deliveries.items()}

    get_active_deliveries(deliveries)

    assert deliveries == snapshot


def test_non_string_delivery_ids_are_preserved():
    deliveries = {
        1: {"status": "in_transit"},
        2: {"status": "delivered"},
        (3, "a"): {"status": "out_for_delivery"},
    }

    assert get_active_deliveries(deliveries) == {
        1: {"status": "in_transit"},
        (3, "a"): {"status": "out_for_delivery"},
    }


def test_status_matching_is_case_sensitive_and_exact():
    deliveries = {
        "d1": {"status": "DISPATCHED"},
        "d2": {"status": "In_Transit"},
        "d3": {"status": "out_for_delivery "},
        "d4": {"status": " dispatched"},
        "d5": {"status": ""},
    }

    assert get_active_deliveries(deliveries) == {}


def test_non_string_status_values_are_excluded():
    deliveries = {
        "d1": {"status": None},
        "d2": {"status": 123},
        "d3": {"status": ["dispatched"]},
        "d4": {"status": "dispatched"},
    }

    assert get_active_deliveries(deliveries) == {
        "d4": {"status": "dispatched"},
    }


def test_none_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_active_deliveries(None)


def test_non_mapping_input_raises_attribute_error():
    for invalid in ([], [{"status": "dispatched"}], "dispatched", 42):
        with pytest.raises(AttributeError):
            get_active_deliveries(invalid)


def test_missing_status_key_raises_key_error():
    deliveries = {
        "d1": {"status": "dispatched"},
        "d2": {"carrier": "UPS"},
    }

    with pytest.raises(KeyError):
        get_active_deliveries(deliveries)


def test_non_subscriptable_delivery_value_raises_type_error():
    for invalid_value in (None, 123, ["dispatched"], "dispatched"):
        with pytest.raises(TypeError):
            get_active_deliveries({"d1": invalid_value})
