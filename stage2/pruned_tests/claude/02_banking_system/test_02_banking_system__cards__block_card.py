import pytest
from cards import block_card


@pytest.fixture
def cards():
    return {"C1": {"blocked": False, "active": True}, "C2": {"blocked": True, "active": True}}


def test_block_default_reason(cards):
    assert block_card(cards, "C1") == (True, "Card blocked: Lost/Stolen")
    assert cards["C1"]["blocked"] is True


def test_block_custom_reason(cards):
    assert block_card(cards, "C1", "Fraud") == (True, "Card blocked: Fraud")


def test_block_empty_reason(cards):
    assert block_card(cards, "C1", "") == (True, "Card blocked: ")


def test_block_does_not_change_other_fields(cards):
    block_card(cards, "C1")
    assert cards["C1"]["active"] is True


def test_block_already_blocked(cards):
    assert block_card(cards, "C2") == (False, "Card already blocked")


def test_block_twice(cards):
    block_card(cards, "C1")
    assert block_card(cards, "C1") == (False, "Card already blocked")


def test_block_unknown_card(cards):
    assert block_card(cards, "X") == (False, "Card not found")


def test_block_empty_cards():
    assert block_card({}, "C1") == (False, "Card not found")


def test_block_missing_blocked_key_raises():
    with pytest.raises(KeyError):
        block_card({"C1": {}}, "C1")


def test_block_none_cards_raises():
    with pytest.raises(TypeError):
        block_card(None, "C1")
