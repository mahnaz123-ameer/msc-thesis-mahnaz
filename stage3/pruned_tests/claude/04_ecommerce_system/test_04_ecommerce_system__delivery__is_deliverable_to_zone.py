import pytest
from delivery import is_deliverable_to_zone


def test_zone_served():
    assert is_deliverable_to_zone(["dhaka", "sylhet"], "dhaka") is True




def test_case_insensitive_target():
    assert is_deliverable_to_zone(["dhaka"], "DHAKA") is True




def test_empty_zones_list():
    assert is_deliverable_to_zone([], "dhaka") is False








def test_works_with_tuple_of_zones():
    assert is_deliverable_to_zone(("dhaka", "sylhet"), "Sylhet") is True


def test_none_target_raises():
    with pytest.raises(AttributeError):
        is_deliverable_to_zone(["dhaka"], None)


def test_non_string_zone_in_list_raises():
    with pytest.raises(AttributeError):
        is_deliverable_to_zone(["dhaka", 5], "dhaka")


def test_none_zones_served_raises():
    with pytest.raises(TypeError):
        is_deliverable_to_zone(None, "dhaka")
