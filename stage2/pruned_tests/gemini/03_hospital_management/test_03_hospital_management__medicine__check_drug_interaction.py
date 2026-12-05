import pytest
from medicine import check_drug_interaction


def test_interaction_exists():
    # Arrange
    db = {("Aspirin", "Warfarin")}
    # Act & Assert
    assert check_drug_interaction("Aspirin", "Warfarin", db) is True


def test_interaction_exists_reversed_order():
    # Arrange
    db = {("Aspirin", "Warfarin")}
    # Act & Assert - function should sort the pair internally
    assert check_drug_interaction("Warfarin", "Aspirin", db) is True


def test_no_interaction():
    # Arrange
    db = {("Aspirin", "Warfarin")}
    # Act & Assert
    assert check_drug_interaction("Aspirin", "Paracetamol", db) is False


def test_empty_database():
    # Arrange
    db = set()
    # Act & Assert
    assert check_drug_interaction("Aspirin", "Warfarin", db) is False


def test_same_drug_comparison():
    # Arrange
    db = {("Aspirin", "Aspirin")}
    # Act & Assert
    assert check_drug_interaction("Aspirin", "Aspirin", db) is True


def test_same_drug_no_self_interaction():
    # Arrange
    db = {("Aspirin", "Warfarin")}
    # Act & Assert
    assert check_drug_interaction("Aspirin", "Aspirin", db) is False


def test_case_sensitivity():
    # Arrange
    db = {("aspirin", "warfarin")}
    # Act & Assert - function does not normalize case, so mismatched cases should not match
    assert check_drug_interaction("Aspirin", "Warfarin", db) is False


def test_invalid_database_type():
    # Arrange - passing a list instead of a set/tuple collection
    db = [("Aspirin", "Warfarin")]
    # Act & Assert - should still work for membership testing if it's iterable containing tuples
    assert check_drug_interaction("Aspirin", "Warfarin", db) is True
