import pytest
from lab import get_test_result


@pytest.fixture
def lab_orders():
    return {
        "L1": {
            "patient_id": "P1",
            "tests": ["CBC", "Glucose"],
            "results": {"CBC": "normal", "Glucose": 180},
            "status": "completed",
        },
        "L2": {
            "patient_id": "P2",
            "tests": ["Lipid"],
            "results": {},
            "status": "pending",
        },
    }


def test_get_existing_result(lab_orders):
    assert get_test_result(lab_orders, "L1", "CBC") == "normal"


def test_get_numeric_result(lab_orders):
    assert get_test_result(lab_orders, "L1", "Glucose") == 180


def test_test_not_in_results_returns_none(lab_orders):
    assert get_test_result(lab_orders, "L1", "Lipid") is None


def test_order_with_no_results_returns_none(lab_orders):
    assert get_test_result(lab_orders, "L2", "Lipid") is None


def test_unknown_order_returns_none(lab_orders):
    assert get_test_result(lab_orders, "L99", "CBC") is None


def test_empty_lab_orders_returns_none():
    assert get_test_result({}, "L1", "CBC") is None


def test_test_name_is_case_sensitive(lab_orders):
    assert get_test_result(lab_orders, "L1", "cbc") is None


def test_result_stored_as_dict_is_returned():
    orders = {"L1": {"results": {"CBC": {"value": 12.5, "unit": "g/dL"}}}}
    assert get_test_result(orders, "L1", "CBC") == {"value": 12.5, "unit": "g/dL"}


def test_none_order_id_returns_none(lab_orders):
    assert get_test_result(lab_orders, None, "CBC") is None


def test_none_test_name_returns_none(lab_orders):
    assert get_test_result(lab_orders, "L1", None) is None


def test_does_not_modify_orders(lab_orders):
    before = {k: dict(v) for k, v in lab_orders.items()}
    get_test_result(lab_orders, "L1", "CBC")
    assert lab_orders == before


def test_missing_results_key_raises_key_error():
    orders = {"L1": {"patient_id": "P1"}}
    with pytest.raises(KeyError):
        get_test_result(orders, "L1", "CBC")


def test_unhashable_order_id_raises_type_error(lab_orders):
    with pytest.raises(TypeError):
        get_test_result(lab_orders, ["L1"], "CBC")
