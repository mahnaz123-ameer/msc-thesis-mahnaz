import pytest
from fraud import check_new_beneficiary_risk


def test_beneficiary_exists_in_known_list():
    """Test that a known beneficiary returns False (no risk)."""
    known_beneficiaries = {
        "acc_123": ["ben_456", "ben_789"],
        "acc_999": ["ben_111"]
    }
    # ben_456 is known for acc_123
    assert check_new_beneficiary_risk("acc_123", "ben_456", known_beneficiaries) is False


def test_beneficiary_not_in_known_list():
    """Test that an unknown beneficiary returns True (risk flagged)."""
    known_beneficiaries = {
        "acc_123": ["ben_456", "ben_789"]
    }
    # ben_999 is not in acc_123's known list
    assert check_new_beneficiary_risk("acc_123", "ben_999", known_beneficiaries) is True


def test_account_id_not_in_dictionary():
    """Test when the account ID itself has no entry in the known_beneficiaries dictionary."""
    known_beneficiaries = {
        "acc_123": ["ben_456"]
    }
    # acc_999 has no entry, should default to empty list, making any beneficiary unknown (True)
    assert check_new_beneficiary_risk("acc_999", "ben_456", known_beneficiaries) is True


def test_empty_known_beneficiaries_dict():
    """Test with an empty dictionary of known beneficiaries."""
    known_beneficiaries = {}
    assert check_new_beneficiary_risk("acc_123", "ben_456", known_beneficiaries) is True


def test_empty_beneficiaries_list_for_account():
    """Test when the account exists but has an empty list of known beneficiaries."""
    known_beneficiaries = {
        "acc_123": []
    }
    assert check_new_beneficiary_risk("acc_123", "ben_456", known_beneficiaries) is True


def test_edge_case_none_values():
    """Test handling of None types for IDs and dictionary if supported/passed."""
    known_beneficiaries = {
        None: [None, "ben_456"]
    }
    # Checking None beneficiary for None account
    assert check_new_beneficiary_risk(None, None, known_beneficiaries) is False
    # Checking unknown beneficiary for None account
    assert check_new_beneficiary_risk(None, "ben_999", known_beneficiaries) is True
