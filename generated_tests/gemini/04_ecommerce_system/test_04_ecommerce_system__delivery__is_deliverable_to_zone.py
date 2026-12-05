import pytest
from delivery import is_deliverable_to_zone


def test_deliverable_exact_match():
    zones = ["North", "South", "East"]
    assert is_deliverable_to_zone(zones, "North") is True


def test_deliverable_case_insensitive():
    zones = ["North", "South", "East"]
    assert is_deliverable_to_zone(zones, "north") is True
    assert is_deliverable_to_zone(zones, "NORTH") is True
    assert is_deliverable_to_zone(["north"], "North") is True


def test_not_deliverable():
    zones = ["North", "South", "East"]
    assert is_deliverable_to_zone(zones, "West") is False


def test_empty_zones_list():
    zones = []
    assert is_deliverable_to_zone(zones, "North") is False


def test_empty_target_zone():
    zones = ["North", "South", "East"]
    assert is_deliverable_to_zone(zones, "") is False


def test_whitespace_in_zones_and_target():
    zones = [" North ", "South"]
    # The function uses .lower() but does not strip whitespace,
    # so " North " != "north" unless exactly matched.
    assert is_deliverable_to_zone(zones, "North") is False
    assert is_deliverable_to_zone(zones, " North ") is True


def test_invalid_types_target_zone():
    zones = ["North", "South"]
    with pytest.raises(AttributeError):
        is_deliverable_to_zone(zones, None)

    with pytest.raises(AttributeError):
        is_deliverable_to_zone(zones, 123)


def test_invalid_types_zones_served():
    # If zones_served is not iterable or contains non-strings without .lower()
    with pytest.raises(TypeError):
        is_deliverable_to_zone(None, "North")

    zones_with_non_string = ["North", 123]
    with pytest.raises(AttributeError):
        is_deliverable_to_zone(zones_with_non_string, "North")
