import pytest

from delivery import get_failed_deliveries


def test_returns_only_failed_deliveries():
    deliveries = {
        "d1": {"status": "delivered", "address": "123 Main St"},
        "d2": {"status": "failed", "address": "456 Oak Ave", "reason": "No answer"},
        "d3": {"status": "pending", "address": "789 Pine Rd"},
        "d4": {"status": "failed", "address": "101 Maple Ln", "reason": "Wrong address"},
    }

    result = get_failed_deliveries(deliveries)

    assert result == {
        "d2": {"status": "failed", "address": "456 Oak Ave", "reason": "No answer"},
        "d4": {"status": "failed", "address": "101 Maple Ln", "reason": "Wrong address"},
    }


def test_all_deliveries_failed():
    deliveries = {
        "d1": {"status": "failed"},
        "d2": {"status": "failed"},
    }

    assert get_failed_deliveries(deliveries) == deliveries


def test_no_deliveries_failed():
    deliveries = {
        "d1": {"status": "delivered"},
        "d2": {"status": "in_transit"},
        "d3": {"status": "pending"},
    }

    assert get_failed_deliveries(deliveries) == {}


def test_empty_deliveries():
    assert get_failed_deliveries({}) == {}


def test_single_failed_delivery():
    deliveries = {101: {"status": "failed", "attempts": 3}}

    assert get_failed_deliveries(deliveries) == {101: {"status": "failed", "attempts": 3}}


def test_status_comparison_is_case_sensitive_and_exact():
    deliveries = {
        "d1": {"status": "FAILED"},
        "d2": {"status": "Failed"},
        "d3": {"status": "failed "},
        "d4": {"status": " failed"},
        "d5": {"status": "failed"},
    }

    assert get_failed_deliveries(deliveries) == {"d5": {"status": "failed"}}


def test_non_string_and_falsy_statuses_are_excluded():
    deliveries = {
        "d1": {"status": None},
        "d2": {"status": ""},
        "d3": {"status": False},
        "d4": {"status": 0},
        "d5": {"status": "failed"},
    }

    assert get_failed_deliveries(deliveries) == {"d5": {"status": "failed"}}


def test_returns_new_dict_without_mutating_input():
    deliveries = {
        "d1": {"status": "failed"},
        "d2": {"status": "delivered"},
    }
    original_snapshot = {k: dict(v) for k, v in deliveries.items()}

    result = get_failed_deliveries(deliveries)
    result["d3"] = {"status": "failed"}

    assert deliveries == original_snapshot
    assert "d3" not in deliveries


@pytest.mark.parametrize("invalid_input", [None, [], [("d1", {"status": "failed"})], "failed", 123])
def test_invalid_deliveries_container_raises_attribute_error(invalid_input):
    with pytest.raises(AttributeError):
        get_failed_deliveries(invalid_input)


def test_missing_status_key_raises_key_error():
    deliveries = {
        "d1": {"status": "failed"},
        "d2": {"address": "456 Oak Ave"},
    }

    with pytest.raises(KeyError):
        get_failed_deliveries(deliveries)


@pytest.mark.parametrize("invalid_entry", [None, 42, "failed", ["failed"]])
def test_non_mapping_delivery_entry_raises_type_error(invalid_entry):
    deliveries = {"d1": invalid_entry}

    with pytest.raises(TypeError):
        get_failed_deliveries(deliveries)
