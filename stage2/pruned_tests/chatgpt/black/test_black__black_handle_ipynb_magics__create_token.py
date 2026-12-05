from black.handle_ipynb_magics import create_token
import re
import pytest


def test_one_character_token_is_a_letter():
    token = create_token(1)
    assert len(token) == 1
    assert re.fullmatch(r"[A-Za-z]", token)


def test_two_character_token_uses_leading_underscore():
    token = create_token(2)
    assert len(token) == 2 and token[0] == "_"
    assert re.fullmatch(r"_[A-Za-z0-9_]", token)


def test_three_character_token_uses_allowed_suffix():
    token = create_token(3)
    assert len(token) == 3 and token[0] == "_"
    assert re.fullmatch(r"_[A-Za-z0-9_]{2}", token)


def test_four_character_token_is_a_bytes_literal():
    token = create_token(4)
    assert len(token) == 4 and token.startswith('b"') and token.endswith('"')
    assert re.fullmatch(r'b"[0-9a-f]+"', token)


def test_five_character_token_has_requested_length():
    token = create_token(5)
    assert len(token) == 5 and re.fullmatch(r'b"[0-9a-f]+"', token)


def test_six_character_token_has_requested_length():
    token = create_token(6)
    assert len(token) == 6 and re.fullmatch(r'b"[0-9a-f]+"', token)


def test_ten_character_token_has_requested_length():
    token = create_token(10)
    assert len(token) == 10 and re.fullmatch(r'b"[0-9a-f]+"', token)


def test_long_token_has_requested_length():
    token = create_token(64)
    assert len(token) == 64 and re.fullmatch(r'b"[0-9a-f]+"', token)


def test_zero_length_is_rejected():
    with pytest.raises(AssertionError):
        create_token(0)


def test_negative_length_is_rejected():
    with pytest.raises(AssertionError):
        create_token(-1)
