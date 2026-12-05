import datetime
import pytest
from arrow.util import iso_to_gregorian


def test_iso_to_gregorian_normal():
    # 2024-01-01 is Monday of ISO week 1 of 2024
    assert iso_to_gregorian(2024, 1, 1) == datetime.date(2024, 1, 1)
    # 2024-12-29 is Sunday of ISO week 52 of 2024
    assert iso_to_gregorian(2024, 52, 7) == datetime.date(2024, 12, 29)


def test_iso_to_gregorian_year_boundary_week():
    # 2021-01-01 is Friday of 2020-W53
    assert iso_to_gregorian(2020, 53, 5) == datetime.date(2021, 1, 1)
    # 2019-12-30 is Monday of 2020-W01
    assert iso_to_gregorian(2020, 1, 1) == datetime.date(2019, 12, 30)


@pytest.mark.parametrize("week", [0, -1, 54, 100])
def test_iso_to_gregorian_invalid_week(week):
    with pytest.raises(ValueError, match="week"):
        iso_to_gregorian(2024, week, 1)


@pytest.mark.parametrize("day", [0, -1, 8, 10])
def test_iso_to_gregorian_invalid_day(day):
    with pytest.raises(ValueError, match="day"):
        iso_to_gregorian(2024, 1, day)


def test_iso_to_gregorian_invalid_types():
    with pytest.raises(TypeError):
        iso_to_gregorian("2024", 1, 1)
