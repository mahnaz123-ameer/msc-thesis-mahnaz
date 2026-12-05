import pytest
from billing import is_insurance_valid


def make_insurance():
    return {
        "P1": {"covered_treatments": ["surgery", "consultation"], "active": True},
        "P2": {"covered_treatments": ["surgery"], "active": False},
        "P3": {"active": True},
        "P4": {"covered_treatments": ["lab"]},
    }


def test_active_policy_covers_treatment():
    assert is_insurance_valid(make_insurance(), "P1", "surgery") is True


def test_active_policy_does_not_cover_treatment():
    assert is_insurance_valid(make_insurance(), "P1", "dental") is False


def test_inactive_policy_returns_false():
    assert is_insurance_valid(make_insurance(), "P2", "surgery") is False


def test_patient_not_in_insurance_returns_false():
    assert is_insurance_valid(make_insurance(), "P99", "surgery") is False


def test_missing_covered_treatments_returns_false():
    assert is_insurance_valid(make_insurance(), "P3", "surgery") is False


def test_missing_active_flag_defaults_false():
    assert not is_insurance_valid(make_insurance(), "P4", "lab")


def test_empty_insurance_returns_false():
    assert is_insurance_valid({}, "P1", "surgery") is False


def test_empty_policy_returns_false():
    assert is_insurance_valid({"P1": {}}, "P1", "surgery") is False


def test_treatment_case_sensitive():
    assert is_insurance_valid(make_insurance(), "P1", "Surgery") is False


def test_does_not_modify_insurance():
    ins = make_insurance()
    is_insurance_valid(ins, "P1", "surgery")
    assert ins == make_insurance()


def test_none_insurance_raises_type_error():
    with pytest.raises(TypeError):
        is_insurance_valid(None, "P1", "surgery")


def test_policy_not_dict_raises_attribute_error():
    with pytest.raises(AttributeError):
        is_insurance_valid({"P1": ["surgery"]}, "P1", "surgery")
