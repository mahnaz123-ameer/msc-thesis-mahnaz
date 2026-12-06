import pytest
from medicine import check_drug_interaction


def test_interaction_exists():
    # Arrange
    db = {("Aspirin", "Warfarin")}
    # Act & Assert
    assert check_drug_interaction("Aspirin", "Warfarin", db) is True






def test_empty_database():
    # Arrange
    db = set()
    # Act & Assert
    assert check_drug_interaction("Aspirin", "Warfarin", db) is False








def test_invalid_database_type():
    # Arrange - passing a list instead of a set/tuple collection
    db = [("Aspirin", "Warfarin")]
    # Act & Assert - should still work for membership testing if it's iterable containing tuples
    assert check_drug_interaction("Aspirin", "Warfarin", db) is True
