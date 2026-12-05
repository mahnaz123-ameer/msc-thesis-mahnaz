import pytest
from medicine import is_safe_for_allergy


def test_is_safe_for_allergy_safe():
    assert is_safe_for_allergy("Paracetamol", ["Penicillin", "Sulfa"]) is True


def test_is_safe_for_allergy_unsafe_exact_and_case_insensitive():
    assert is_safe_for_allergy("Penicillin", ["penicillin"]) is False
    assert is_safe_for_allergy("AMOXICILLIN", ["Amoxicillin"]) is False


def test_is_safe_for_allergy_substring_match():
    assert is_safe_for_allergy("Benzylpenicillin", ["penicillin"]) is False


def test_is_safe_for_allergy_empty_or_none_allergies():
    assert is_safe_for_allergy("Penicillin", []) is True
    assert is_safe_for_allergy("Penicillin", None) is True


def test_is_safe_for_allergy_empty_medicine_name():
    assert is_safe_for_allergy("", ["Penicillin"]) is True
    assert is_safe_for_allergy("", [""]) is False


def test_is_safe_for_allergy_invalid_inputs():
    with pytest.raises(AttributeError):
        is_safe_for_allergy(None, ["Penicillin"])
    with pytest.raises(AttributeError):
        is_safe_for_allergy("Paracetamol", [None])
    with pytest.raises(TypeError):
        is_safe_for_allergy("Paracetamol", 123)
