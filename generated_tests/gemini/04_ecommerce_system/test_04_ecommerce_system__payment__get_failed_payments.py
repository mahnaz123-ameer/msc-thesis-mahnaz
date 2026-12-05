from collections import OrderedDict
from types import MappingProxyType

import pytest

from payment import get_failed_payments


def test_mixed_statuses_returns_only_failed():
    payments = {
        "p1": {"status": "failed", "amount": 50.0},
        "p2": {"status": "completed", "amount": 100.0},
        "p3": {"status": "pending", "amount": 25.0},
        "p4": {"status": "failed", "amount": 75.5, "reason": "insufficient_funds"},
        "p5": {"status": "refunded", "amount": 10.0},
    }

    result = get_failed_payments(payments)

    assert result == {
        "p1": {"status": "failed", "amount": 50.0},
        "p4": {"status": "failed", "amount": 75.5, "reason": "insufficient_funds"},
    }


def test_all_failed_payments():
    payments = {
        "p1": {"status": "failed", "amount": 10},
        "p2": {"status": "failed", "amount": 20},
    }

    result = get_failed_payments(payments)

    assert result == payments
    assert result is not payments


def test_no_failed_payments():
    payments = {
        "p1": {"status": "completed", "amount": 10},
        "p2": {"status": "pending", "amount": 20},
        "p3": {"status": "cancelled", "amount": 30},
    }

    result = get_failed_payments(payments)

    assert result == {}


def test_single_failed_payment():
    payments = {"only": {"status": "failed"}}

    assert get_failed_payments(payments) == {"only": {"status": "failed"}}


def test_empty_payments_dict():
    assert get_failed_payments({}) == {}


def test_preserves_insertion_order():
    payments = {
        "p3": {"status": "failed"},
        "p1": {"status": "completed"},
        "p2": {"status": "failed"},
        "p0": {"status": "failed"},
    }

    result = get_failed_payments(payments)

    assert list(result.keys()) == ["p3", "p2", "p0"]


def test_non_string_payment_ids():
    payments = {
        1: {"status": "failed"},
        2: {"status": "completed"},
        (3, "retry"): {"status": "failed"},
    }

    result = get_failed_payments(payments)

    assert result == {
        1: {"status": "failed"},
        (3, "retry"): {"status": "failed"},
    }


def test_status_comparison_is_case_sensitive_and_exact():
    payments = {
        "upper": {"status": "FAILED"},
        "title": {"status": "Failed"},
        "leading_space": {"status": " failed"},
        "trailing_space": {"status": "failed "},
        "exact": {"status": "failed"},
    }

    result = get_failed_payments(payments)

    assert result == {"exact": {"status": "failed"}}


@pytest.mark.parametrize(
    "status_value",
    [None, "", False, 0, 1, ["failed"], {"status": "failed"}],
)
def test_non_matching_and_non_string_status_values_excluded(status_value):
    payments = {"p1": {"status": status_value}}

    assert get_failed_payments(payments) == {}


def test_accepts_ordered_dict_and_mapping_proxy():
    ordered = OrderedDict(
        [
            ("a", {"status": "failed"}),
            ("b", {"status": "completed"}),
        ]
    )
    proxy = MappingProxyType({"x": MappingProxyType({"status": "failed"})})

    assert get_failed_payments(ordered) == {"a": {"status": "failed"}}
    assert get_failed_payments(proxy) == {"x": MappingProxyType({"status": "failed"})}


def test_does_not_mutate_input_dict():
    payments = {
        "p1": {"status": "failed", "amount": 10},
        "p2": {"status": "completed", "amount": 20},
    }
    snapshot = {k: dict(v) for k, v in payments.items()}

    result = get_failed_payments(payments)
    result["p3"] = {"status": "failed"}

    assert payments == snapshot


@pytest.mark.parametrize("invalid_payments", [None, [], (), set(), 123, "failed"])
def test_invalid_payments_container_raises_attribute_error(invalid_payments):
    with pytest.raises(AttributeError):
        get_failed_payments(invalid_payments)


def test_missing_status_key_raises_key_error():
    payments = {"p1": {"amount": 42.0}}

    with pytest.raises(KeyError):
        get_failed_payments(payments)


@pytest.mark.parametrize("invalid_entry", [None, 123, ["failed"], "failed"])
def test_non_mapping_payment_entry_raises_type_error(invalid_entry):
    payments = {"p1": invalid_entry}

    with pytest.raises(TypeError):
        get_failed_payments(payments)
