from types import SimpleNamespace
from unittest.mock import patch
import pytest

from rich._unicode_data import load


@pytest.fixture(autouse=True)
def _clear_load_cache():
    load.cache_clear()
    yield
    load.cache_clear()


def test_load_latest_version_by_default():
    fake_table = object()
    fake_module = SimpleNamespace(cell_table=fake_table)

    with (
        patch.dict("os.environ", {}, clear=False),
        patch("rich._unicode_data.VERSIONS", ["14.0.0", "15.1.0"]),
        patch("rich._unicode_data.import_module", return_value=fake_module) as imp_mock,
    ):
        os_env_without_var = {
            k: v for k, v in __import__("os").environ.items() if k != "UNICODE_VERSION"
        }
        with patch.dict("os.environ", os_env_without_var, clear=True):
            result = load("auto")

    assert result is fake_table
    imp_mock.assert_called_once_with(".unicode15-1-0", "rich._unicode_data")


def test_load_explicit_supported_version():
    fake_table = object()
    fake_module = SimpleNamespace(cell_table=fake_table)

    with (
        patch("rich._unicode_data.VERSIONS", ["13.0.0", "14.0.0"]),
        patch("rich._unicode_data.VERSION_SET", {"13.0.0", "14.0.0"}),
        patch("rich._unicode_data._parse_version", return_value=(13, 0, 0)),
        patch("rich._unicode_data.import_module", return_value=fake_module) as imp_mock,
    ):
        result = load("13.0.0")

    assert result is fake_table
    imp_mock.assert_called_once_with(".unicode13-0-0", "rich._unicode_data")


def test_load_auto_uses_valid_env_var_and_falls_back_on_invalid_env_var():
    fake_table_a = object()
    fake_table_b = object()

    def fake_parse(ver: str):
        if ver == "14.0.0":
            return (14, 0, 0)
        if ver == "15.0.0":
            return (15, 0, 0)
        raise ValueError("invalid version")

    def fake_import(mod_name: str, _pkg: str):
        if mod_name == ".unicode14-0-0":
            return SimpleNamespace(cell_table=fake_table_a)
        return SimpleNamespace(cell_table=fake_table_b)

    with (
        patch("rich._unicode_data.VERSIONS", ["14.0.0", "15.0.0"]),
        patch("rich._unicode_data.VERSION_SET", {"14.0.0", "15.0.0"}),
        patch("rich._unicode_data.VERSION_ORDER", [(14, 0, 0), (15, 0, 0)]),
        patch("rich._unicode_data._parse_version", side_effect=fake_parse),
        patch("rich._unicode_data.import_module", side_effect=fake_import),
    ):
        with patch.dict("os.environ", {"UNICODE_VERSION": "14.0.0"}):
            assert load("auto") is fake_table_a

        load.cache_clear()

        with patch.dict("os.environ", {"UNICODE_VERSION": "not-a-version"}):
            assert load("auto") is fake_table_b


def test_load_unlisted_version_bisects_to_closest_lower_version():
    fake_table = object()
    fake_module = SimpleNamespace(cell_table=fake_table)

    with (
        patch("rich._unicode_data.VERSIONS", ["12.0.0", "14.0.0", "15.0.0"]),
        patch("rich._unicode_data.VERSION_SET", {"12.0.0", "14.0.0", "15.0.0"}),
        patch("rich._unicode_data.VERSION_ORDER", [(12, 0, 0), (14, 0, 0), (15, 0, 0)]),
        patch("rich._unicode_data._parse_version", return_value=(14, 5, 0)),
        patch("rich._unicode_data.import_module", return_value=fake_module) as imp_mock,
    ):
        result = load("14.5.0")

    assert result is fake_table
    imp_mock.assert_called_once_with(".unicode14-0-0", "rich._unicode_data")


def test_load_invalid_version_string_falls_back_to_latest():
    fake_table = object()
    fake_module = SimpleNamespace(cell_table=fake_table)

    def fake_parse(ver: str):
        if ver == "15.0.0":
            return (15, 0, 0)
        raise ValueError("bad version")

    with (
        patch("rich._unicode_data.VERSIONS", ["14.0.0", "15.0.0"]),
        patch("rich._unicode_data.VERSION_SET", {"14.0.0", "15.0.0"}),
        patch("rich._unicode_data.VERSION_ORDER", [(14, 0, 0), (15, 0, 0)]),
        patch("rich._unicode_data._parse_version", side_effect=fake_parse),
        patch("rich._unicode_data.import_module", return_value=fake_module) as imp_mock,
    ):
        result = load("invalid_version")

    assert result is fake_table
    imp_mock.assert_called_once_with(".unicode15-0-0", "rich._unicode_data")


def test_load_unhashable_input_raises_type_error():
    with pytest.raises(TypeError):
        load(["15.0.0"])  # type: ignore[arg-type]
