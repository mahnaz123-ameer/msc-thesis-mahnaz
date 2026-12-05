import pytest
from cards import unblock_card


@pytest.fixture
def cards():
    return {"C1": {"blocked": True, "active": True}, "C2": {"blocked": False, "active": True}}


def test_unblock_blocked_card(cards):
    assert unblock_card(cards, "C1") == (True, "Card unblocked")
    assert cards["C1"]["blocked"] is False


def test_unblock_not_blocked(cards):
    assert unblock_card(cards, "C2") == (False, "Card is not blocked")


def test_unblock_twice(cards):
    unblock_card(cards, "C1")
    assert unblock_card(cards, "C1") == (False, "Card is not blocked")


def test_unblock_keeps_other_fields(cards):
    unblock_card(cards, "C1")
    assert cards["C1"]["active"] is True


def test_unblock_unknown_card(cards):
    assert unblock_card(cards, "X") == (False, "Card not found")


def test_unblock_empty_cards():
    assert unblock_card({}, "C1") == (False, "Card not found")


def test_unblock_missing_blocked_key_raises():
    with pytest.raises(KeyError):
        unblock_card({"C1": {}}, "C1")


def test_unblock_none_cards_raises():
    with pytest.raises(TypeError):
        unblock_card(None, "C1")
