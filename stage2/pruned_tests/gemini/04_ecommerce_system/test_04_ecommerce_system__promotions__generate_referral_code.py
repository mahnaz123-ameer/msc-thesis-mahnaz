import pytest
from promotions import generate_referral_code


def test_generate_referral_code_normal_integer():
    """Test generating a referral code for a standard integer user ID."""
    assert generate_referral_code(12345) == "REF12345"


def test_generate_referral_code_normal_string():
    """Test generating a referral code for a standard string user ID."""
    assert generate_referral_code("abcde") == "REFABCDE"


def test_generate_referral_code_lowercase_string():
    """Test that lowercase string user IDs are converted to uppercase."""
    assert generate_referral_code("user123") == "REFUSER1"


def test_generate_referral_code_long_input():
    """Test that user IDs longer than 6 characters are truncated to the first 6 characters."""
    assert generate_referral_code("abcdefghijkl") == "REFABCDE"
    assert generate_referral_code(1234567890) == "REF12345"


def test_generate_referral_code_short_input():
    """Test user IDs that are shorter than 6 characters."""
    assert generate_referral_code("ab") == "REFAB"
    assert generate_referral_code(7) == "REF7"


def test_generate_referral_code_empty_string():
    """Test generating a referral code for an empty string user ID."""
    assert generate_referral_code("") == "REF"


def test_generate_referral_code_special_characters():
    """Test user IDs containing special characters or symbols."""
    assert generate_referral_code("a-b_c!d") == "REFA-B_C"


def test_generate_referral_code_none_raises_error():
    """Test that passing None as a user_id raises a TypeError due to string conversion/slicing."""
    with pytest.raises(TypeError):
        generate_referral_code(None)
