import pytest
from billing import calculate_lab_test_fee


@pytest.mark.parametrize("test_name, fee", [
    ("blood_test", 500), ("urine_test", 300), ("x_ray", 1500), ("mri", 8000),
    ("ct_scan", 5000), ("ecg", 800), ("ultrasound", 2000), ("biopsy", 3000),
    ("covid_test", 1200), ("culture_test", 1500),
])
def test_single_test_fee(test_name, fee):
    assert calculate_lab_test_fee([test_name]) == fee


def test_multiple_tests_summed():
    assert calculate_lab_test_fee(["blood_test", "x_ray", "ecg"]) == 2800


def test_duplicate_tests_counted_twice():
    assert calculate_lab_test_fee(["blood_test", "blood_test"]) == 1000


def test_empty_list_returns_zero():
    assert calculate_lab_test_fee([]) == 0


def test_tuple_input():
    assert calculate_lab_test_fee(("mri", "ct_scan")) == 13000


def test_unknown_test_returns_none():
    assert calculate_lab_test_fee(["dna_test"]) is None


def test_unknown_test_among_valid_returns_none():
    assert calculate_lab_test_fee(["blood_test", "unknown", "mri"]) is None


def test_case_sensitive_names():
    assert calculate_lab_test_fee(["MRI"]) is None


def test_string_instead_of_list_returns_none():
    assert calculate_lab_test_fee("mri") is None


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_lab_test_fee(None)


def test_unhashable_item_raises_type_error():
    with pytest.raises(TypeError):
        calculate_lab_test_fee([["mri"]])
