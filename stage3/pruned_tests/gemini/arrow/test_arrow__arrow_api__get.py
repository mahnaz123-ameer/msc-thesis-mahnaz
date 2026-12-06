from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import pytest
from arrow.api import get
from arrow.arrow import Arrow


def test_get_current_utc():
    result = get()
    assert isinstance(result, Arrow)


def test_get_with_tzinfo_string():
    result = get(tzinfo="Europe/Paris")
    assert isinstance(result, Arrow)
    assert result.tzinfo.key == "Europe/Paris"


def test_get_with_tzinfo_object():
    tz = ZoneInfo("America/New_York")
    result = get(tzinfo=tz)
    assert isinstance(result, Arrow)
    assert result.tzinfo == tz


def test_get_with_locale():
    result = get(locale="fr")
    assert isinstance(result, Arrow)
    assert result.locale == "fr"


def test_get_with_normalize_whitespace():
    result = get(normalize_whitespace=True)
    assert isinstance(result, Arrow)


def test_get_combined_arguments():
    result = get(locale="es", tzinfo="UTC", normalize_whitespace=True)
    assert isinstance(result, Arrow)
    assert result.locale == "es"
    assert result.tzinfo == timezone.utc


def test_get_invalid_tzinfo_type():
    with pytest.raises((TypeError, ValueError)):
        get(tzinfo=12345)


def test_get_invalid_locale_type():
    with pytest.raises((TypeError, AttributeError)):
        get(locale=123)
