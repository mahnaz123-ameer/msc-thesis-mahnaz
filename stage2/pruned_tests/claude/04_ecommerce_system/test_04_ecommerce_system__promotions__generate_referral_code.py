import pytest
from promotions import generate_referral_code


def test_short_lowercase_id():
    assert generate_referral_code("abc") == "REFABC"


def test_id_truncated_to_six_chars():
    assert generate_referral_code("abcdefgh") == "REFABCDEF"


def test_id_exactly_six_chars():
    assert generate_referral_code("user01") == "REFUSER01"


def test_already_uppercase():
    assert generate_referral_code("XYZ") == "REFXYZ"


def test_integer_id():
    assert generate_referral_code(12345678) == "REF123456"


def test_small_integer_id():
    assert generate_referral_code(7) == "REF7"


def test_empty_string_id():
    assert generate_referral_code("") == "REF"


def test_none_id_is_stringified():
    assert generate_referral_code(None) == "REFNONE"


def test_code_starts_with_ref():
    assert generate_referral_code("someone").startswith("REF")


def test_max_length_is_nine():
    assert len(generate_referral_code("a" * 50)) == 9


def test_deterministic():
    assert generate_referral_code("u123") == generate_referral_code("u123")


def test_ids_sharing_prefix_collide():
    assert generate_referral_code("abcdef1") == generate_referral_code("abcdef2")


def test_special_characters_preserved():
    assert generate_referral_code("a-b_c") == "REFA-B_C"
