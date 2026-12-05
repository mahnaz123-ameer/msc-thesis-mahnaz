import pytest
from delivery import is_deliverable_to_zone


def test_zone_served():
    assert is_deliverable_to_zone(["dhaka", "sylhet"], "dhaka") is True


def test_zone_not_served():
    assert is_deliverable_to_zone(["dhaka", "sylhet"], "chittagong") is False


def test_case_insensitive_target():
    assert is_deliverable_to_zone(["dhaka"], "DHAKA") is True


def test_case_insensitive_served_list():
    assert is_deliverable_to_zone(["Dhaka", "SYLHET"], "sylhet") is True


def test_empty_zones_list():
    assert is_deliverable_to_zone([], "dhaka") is False


def test_partial_match_not_accepted():
    assert is_deliverable_to_zone(["dhaka"], "dhak") is False


def test_empty_string_target_not_served():
    assert is_deliverable_to_zone(["dhaka"], "") is False


def test_empty_string_target_served_when_listed():
    assert is_deliverable_to_zone([""], "") is True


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
