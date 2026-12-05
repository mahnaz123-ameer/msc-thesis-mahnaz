import pytest

from rich._unicode_data import load


@pytest.fixture(autouse=True)
def clean_cache_and_environment(monkeypatch):
    monkeypatch.delenv("UNICODE_VERSION", raising=False)
    load.cache_clear()
    yield
    load.cache_clear()


def test_latest_returns_cell_table():
    table = load("latest")
    assert isinstance(table.unicode_version, str)
    assert len(table.widths) > 0
    assert hasattr(table, "narrow_to_wide")


def test_default_argument_matches_latest():
    assert load() == load("latest")


def test_auto_without_environment_variable_uses_latest():
    assert load("auto") == load("latest")


def test_auto_uses_environment_variable(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "9.0.0")
    assert load("auto").unicode_version == "9.0.0"


def test_auto_accepts_short_environment_version(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "9")
    assert load("auto").unicode_version == "9.0.0"


def test_auto_with_invalid_environment_variable_uses_latest(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "not-a-version")
    assert load("auto") == load("latest")


def test_auto_with_empty_environment_variable_uses_latest(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "")
    assert load("auto") == load("latest")


def test_auto_with_latest_in_environment_uses_latest(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "latest")
    assert load("auto") == load("latest")


def test_explicit_version_ignores_environment_variable(monkeypatch):
    monkeypatch.setenv("UNICODE_VERSION", "9.0.0")
    assert load("4.1.0").unicode_version == "4.1.0"


def test_exact_version_is_loaded():
    assert load("9.0.0").unicode_version == "9.0.0"


def test_major_only_version_is_padded():
    assert load("9").unicode_version == "9.0.0"


def test_major_minor_version_is_padded():
    assert load("9.0").unicode_version == "9.0.0"


def test_extra_version_components_are_ignored():
    assert load("9.0.0.5").unicode_version == "9.0.0"


def test_unknown_patch_version_uses_previous_version():
    assert load("9.0.1").unicode_version == "9.0.0"


def test_version_older_than_all_uses_earliest():
    assert load("1.0.0").unicode_version == "4.1.0"


def test_zero_version_uses_earliest():
    assert load("0").unicode_version == "4.1.0"


def test_version_newer_than_all_uses_latest():
    assert load("999.0.0") == load("latest")


def test_invalid_version_string_uses_latest():
    assert load("invalid") == load("latest")


def test_empty_version_string_uses_latest():
    assert load("") == load("latest")


def test_malformed_dotted_version_uses_latest():
    assert load("9..0") == load("latest")


def test_repeated_call_returns_cached_object():
    first = load("9.0.0")
    second = load("9.0.0")
    assert first is second
    assert load.cache_info().hits == 1


def test_widths_are_valid_ordered_ranges():
    widths = load("latest").widths
    assert all(start <= end for start, end, _ in widths)
    assert all(
        previous[1] < current[0] for previous, current in zip(widths, widths[1:])
    )


def test_none_version_raises_error():
    with pytest.raises((AttributeError, TypeError)):
        load(None)


def test_integer_version_raises_error():
    with pytest.raises((AttributeError, TypeError)):
        load(9)


def test_unhashable_version_raises_type_error():
    with pytest.raises(TypeError):
        load(["9.0.0"])
