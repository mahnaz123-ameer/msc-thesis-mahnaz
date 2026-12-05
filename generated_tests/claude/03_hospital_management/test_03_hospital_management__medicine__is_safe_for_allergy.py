import pytest
from medicine import is_safe_for_allergy


def test_no_allergies_is_safe():
    assert is_safe_for_allergy("Penicillin", []) is True


def test_none_allergies_is_safe():
    assert is_safe_for_allergy("Penicillin", None) is True


def test_exact_match_unsafe():
    assert is_safe_for_allergy("Penicillin", ["Penicillin"]) is False


def test_case_insensitive_match():
    assert is_safe_for_allergy("PENICILLIN", ["penicillin"]) is False
    assert is_safe_for_allergy("penicillin", ["PeNiCiLLiN"]) is False


def test_substring_match_unsafe():
    assert is_safe_for_allergy("Amoxicillin-Clavulanate", ["amoxicillin"]) is False


def test_unrelated_allergy_safe():
    assert is_safe_for_allergy("Paracetamol", ["Penicillin", "Sulfa"]) is True


def test_one_of_many_allergies_matches():
    assert is_safe_for_allergy("Sulfamethoxazole", ["Latex", "sulfa", "Peanut"]) is False


def test_allergy_longer_than_name_safe():
    assert is_safe_for_allergy("Pen", ["Penicillin"]) is True


def test_empty_string_allergy_matches_everything():
    assert is_safe_for_allergy("Paracetamol", [""]) is False


def test_tuple_allergies():
    assert is_safe_for_allergy("Aspirin", ("aspirin",)) is False


def test_none_medicine_name_raises():
    with pytest.raises(AttributeError):
        is_safe_for_allergy(None, ["Penicillin"])


def test_non_string_allergy_raises():
    with pytest.raises(AttributeError):
        is_safe_for_allergy("Aspirin", [123])
