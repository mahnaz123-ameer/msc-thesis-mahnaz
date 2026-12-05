import pytest
from billing import calculate_lab_test_fee


def test_single_known_test():
    assert calculate_lab_test_fee(["blood_test"]) == 500


def test_multiple_known_tests():
    assert calculate_lab_test_fee(["blood_test", "x_ray", "mri"]) == 10000


def test_duplicate_tests():
    assert calculate_lab_test_fee(["ecg", "ecg"]) == 1600


def test_all_supported_tests():
    all_tests = [
        "blood_test", "urine_test", "x_ray", "mri", "ct_scan",
        "ecg", "ultrasound", "biopsy", "covid_test", "culture_test",
    ]
    assert calculate_lab_test_fee(all_tests) == 23800


def test_empty_test_list():
    assert calculate_lab_test_fee([]) == 0


def test_tuple_input():
    assert calculate_lab_test_fee(("urine_test", "biopsy")) == 3300


def test_unknown_test_returns_none():
    assert calculate_lab_test_fee(["unknown_test"]) is None


def test_mixed_valid_and_unknown_test():
    assert calculate_lab_test_fee(["blood_test", "invalid_test"]) is None


def test_case_sensitive_test_name():
    assert calculate_lab_test_fee(["Blood_Test"]) is None


def test_none_element_in_list():
    assert calculate_lab_test_fee([None]) is None


def test_non_iterable_raises_type_error():
    with pytest.raises(TypeError):
        calculate_lab_test_fee(None)
