import pytest
from lab import has_critical_results


# Assumed structure: each order has "results" mapping test name -> result dict
# with a "status" (e.g. "normal"/"abnormal") used by get_abnormal_results.
@pytest.fixture
def lab_orders():
    return {
        "L1": {
            "patient_id": "P1",
            "tests": ["CBC", "Glucose", "Potassium"],
            "results": {
                "CBC": {"value": 13.5, "status": "normal"},
                "Glucose": {"value": 250, "status": "abnormal"},
                "Potassium": {"value": 6.8, "status": "abnormal"},
            },
            "status": "completed",
        },
        "L2": {
            "patient_id": "P2",
            "tests": ["CBC"],
            "results": {"CBC": {"value": 14.0, "status": "normal"}},
            "status": "completed",
        },
    }


def test_critical_test_with_abnormal_result_returns_true(lab_orders):
    assert has_critical_results(lab_orders, "L1", ["Potassium"]) is True


def test_one_of_several_critical_tests_abnormal(lab_orders):
    assert has_critical_results(lab_orders, "L1", ["Troponin", "Glucose"]) is True


def test_critical_test_with_normal_result_returns_false(lab_orders):
    assert has_critical_results(lab_orders, "L1", ["CBC"]) is False


def test_all_results_normal_returns_false(lab_orders):
    assert has_critical_results(lab_orders, "L2", ["CBC", "Glucose"]) is False


def test_critical_test_not_in_order_returns_false(lab_orders):
    assert has_critical_results(lab_orders, "L1", ["Troponin"]) is False


def test_empty_critical_tests_returns_false(lab_orders):
    assert has_critical_results(lab_orders, "L1", []) is False


def test_critical_tests_as_tuple(lab_orders):
    assert has_critical_results(lab_orders, "L1", ("Glucose",)) is True


def test_critical_tests_as_set(lab_orders):
    assert has_critical_results(lab_orders, "L1", {"Glucose", "CBC"}) is True


def test_test_name_case_sensitive(lab_orders):
    assert has_critical_results(lab_orders, "L1", ["glucose"]) is False


def test_returns_bool(lab_orders):
    assert isinstance(has_critical_results(lab_orders, "L1", ["Glucose"]), bool)


def test_does_not_modify_orders(lab_orders):
    import copy
    before = copy.deepcopy(lab_orders)
    has_critical_results(lab_orders, "L1", ["Glucose"])
    assert lab_orders == before


def test_none_critical_tests_raises_type_error(lab_orders):
    with pytest.raises(TypeError):
        has_critical_results(lab_orders, "L1", None)
