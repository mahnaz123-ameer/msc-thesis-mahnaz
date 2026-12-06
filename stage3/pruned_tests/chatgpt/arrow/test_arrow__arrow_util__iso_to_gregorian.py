from arrow.util import iso_to_gregorian
import json
import pytest




def test_iso_to_gregorian_03_one_iso_year():
    result = iso_to_gregorian(iso_year=1, iso_week=1, iso_day=1)
    assert type(result).__name__ == 'date'



def test_iso_to_gregorian_06_negative_iso_year():
    with pytest.raises(ValueError):
        iso_to_gregorian(iso_year=-1, iso_week=1, iso_day=1)



def test_iso_to_gregorian_09_zero_iso_week():
    with pytest.raises(ValueError):
        iso_to_gregorian(iso_year=2026, iso_week=0, iso_day=1)

def test_iso_to_gregorian_10_iso_week():
    result = iso_to_gregorian(iso_year=2026, iso_week=10, iso_day=1)
    assert type(result).__name__ == 'date'
