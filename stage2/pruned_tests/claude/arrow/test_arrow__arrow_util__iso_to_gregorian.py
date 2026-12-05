import datetime

import pytest
from arrow.util import iso_to_gregorian


def test_known_date():
    assert iso_to_gregorian(2020, 1, 1) == datetime.date(2019, 12, 30)


def test_week_one_starts_in_same_year():
    assert iso_to_gregorian(2018, 1, 1) == datetime.date(2018, 1, 1)


def test_last_day_of_week():
    assert iso_to_gregorian(2018, 1, 7) == datetime.date(2018, 1, 7)


def test_week_53():
    assert iso_to_gregorian(2020, 53, 7) == datetime.date(2021, 1, 3)


def test_mid_year():
    assert iso_to_gregorian(2023, 26, 3) == datetime.date(2023, 6, 28)


@pytest.mark.parametrize("year,week,day", [
    (2000, 1, 1), (2004, 53, 5), (2015, 10, 4), (2024, 52, 7), (1999, 30, 2),
])
def test_matches_stdlib_fromisocalendar(year, week, day):
    expected = datetime.date.fromisocalendar(year, week, day)
    assert iso_to_gregorian(year, week, day) == expected


@pytest.mark.parametrize("date", [
    datetime.date(2021, 3, 14), datetime.date(2016, 2, 29), datetime.date(2010, 12, 31),
])
def test_roundtrip_with_isocalendar(date):
    y, w, d = date.isocalendar()
    assert iso_to_gregorian(y, w, d) == date


def test_returns_date_instance():
    result = iso_to_gregorian(2021, 5, 2)
    assert isinstance(result, datetime.date)
    assert not isinstance(result, datetime.datetime)


@pytest.mark.parametrize("week", [0, 54, -1, 100])
def test_invalid_week(week):
    with pytest.raises(ValueError, match="week"):
        iso_to_gregorian(2020, week, 1)


@pytest.mark.parametrize("day", [0, 8, -1])
def test_invalid_day(day):
    with pytest.raises(ValueError, match="day"):
        iso_to_gregorian(2020, 1, day)


def test_week_checked_before_day():
    with pytest.raises(ValueError, match="week"):
        iso_to_gregorian(2020, 0, 0)


def test_invalid_year():
    with pytest.raises(ValueError):
        iso_to_gregorian(0, 1, 1)


def test_non_int_week_raises():
    with pytest.raises(TypeError):
        iso_to_gregorian(2020, "1", 1)
