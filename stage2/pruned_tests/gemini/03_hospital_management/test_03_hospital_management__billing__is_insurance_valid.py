import pytest
from billing import is_insurance_valid


def test_valid_active_insurance_and_covered_treatment():
    insurance = {
        "P001": {"covered_treatments": ["surgery", "mri"], "active": True}
    }
    assert is_insurance_valid(insurance, "P001", "surgery") is True


def test_treatment_not_covered():
    insurance = {
        "P001": {"covered_treatments": ["surgery"], "active": True}
    }
    assert is_insurance_valid(insurance, "P001", "dental") is False


def test_inactive_policy():
    insurance = {
        "P001": {"covered_treatments": ["surgery"], "active": False}
    }
    assert is_insurance_valid(insurance, "P001", "surgery") is False


def test_patient_not_found():
    insurance = {
        "P001": {"covered_treatments": ["surgery"], "active": True}
    }
    assert is_insurance_valid(insurance, "P999", "surgery") is False


def test_empty_insurance_dict():
    assert is_insurance_valid({}, "P001", "surgery") is False


def test_missing_covered_treatments_key():
    insurance = {"P001": {"active": True}}
    assert is_insurance_valid(insurance, "P001", "surgery") is False


def test_missing_active_key():
    insurance = {"P001": {"covered_treatments": ["surgery"]}}
    assert is_insurance_valid(insurance, "P001", "surgery") is False


def test_none_insurance_raises_type_error():
    with pytest.raises(TypeError):
        is_insurance_valid(None, "P001", "surgery")


def test_none_policy_raises_attribute_error():
    with pytest.raises(AttributeError):
        is_insurance_valid({"P001": None}, "P001", "surgery")
