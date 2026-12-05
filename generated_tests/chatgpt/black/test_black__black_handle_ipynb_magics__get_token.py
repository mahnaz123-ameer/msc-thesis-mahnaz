from black.handle_ipynb_magics import get_token
import pytest


def test_token_length_matches_magic_length():
    token = get_token("source", "magic")
    assert isinstance(token, str) and len(token) == len("magic")


def test_token_is_not_in_source():
    src = "cell contents with existing value"
    token = get_token(src, "magic")
    assert token not in src


def test_token_is_not_in_existing_tokens():
    blocked = {"already-used-token"}
    token = get_token("source", "magic", blocked)
    assert token not in blocked


def test_short_magic_gets_one_character_token():
    assert len(get_token("", "x")) == 1


def test_two_character_magic_gets_two_character_token():
    assert len(get_token("", "xy")) == 2


def test_three_character_magic_gets_three_character_token():
    assert len(get_token("", "xyz")) == 3


def test_longer_magic_gets_equal_length_token():
    magic = "%%timeit"
    assert len(get_token("", magic)) == len(magic)


def test_retries_when_candidate_occurs_in_source(monkeypatch):
    import black.handle_ipynb_magics as magics
    candidates = iter(["used", "fresh"])
    monkeypatch.setattr(magics, "create_token", lambda n: next(candidates))
    assert get_token("used", "magic") == "fresh"


def test_retries_when_candidate_is_already_used(monkeypatch):
    import black.handle_ipynb_magics as magics
    candidates = iter(["used", "fresh!"])
    monkeypatch.setattr(magics, "create_token", lambda n: next(candidates))
    assert get_token("", "magic!", {"used"}) == "fresh!"


def test_empty_magic_is_rejected():
    with pytest.raises(AssertionError):
        get_token("source", "")
