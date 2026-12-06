from cards import issue_card
import json
import pytest


def test_issue_card_01_normal_example():
    result = issue_card(cards={}, card_id='CAR001', account_id='ACC001')
    assert type(result).__name__ == 'tuple'

def test_issue_card_02_none_input_cards():
    with pytest.raises(TypeError):
        issue_card(cards=None, card_id='CAR001', account_id='ACC001')

def test_issue_card_03_unmatched_key_cards():
    result = issue_card(cards={'__edge__': 1}, card_id='CAR001', account_id='ACC001')
    assert type(result).__name__ == 'tuple'



def test_issue_card_06_none_input_card_id():
    result = issue_card(cards={}, card_id=None, account_id='ACC001')
    assert type(result).__name__ == 'tuple'




def test_issue_card_10_none_input_account_id():
    result = issue_card(cards={}, card_id='CAR001', account_id=None)
    assert type(result).__name__ == 'tuple'
