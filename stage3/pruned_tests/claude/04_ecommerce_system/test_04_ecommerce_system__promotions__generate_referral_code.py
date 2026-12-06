import pytest
from promotions import generate_referral_code




def test_id_truncated_to_six_chars():
    assert generate_referral_code("abcdefgh") == "REFABCDEF"






def test_integer_id():
    assert generate_referral_code(12345678) == "REF123456"






def test_none_id_is_stringified():
    assert generate_referral_code(None) == "REFNONE"


def test_code_starts_with_ref():
    assert generate_referral_code("someone").startswith("REF")


def test_max_length_is_nine():
    assert len(generate_referral_code("a" * 50)) == 9




def test_ids_sharing_prefix_collide():
    assert generate_referral_code("abcdef1") == generate_referral_code("abcdef2")


