import os
from unittest.mock import patch
from click.utils import get_app_dir


def test_get_app_dir_force_posix():
    with patch.dict(os.environ, {"HOME": "/home/tester"}, clear=False):
        res = get_app_dir("Foo Bar", force_posix=True)
        assert res.endswith("/.foo-bar")


def test_get_app_dir_darwin():
    with (
        patch("click.utils.WIN", False),
        patch("sys.platform", "darwin"),
        patch("os.path.expanduser", return_value="/Users/tester/Library/Application Support"),
    ):
        assert get_app_dir("My App") == os.path.join(
            "/Users/tester/Library/Application Support", "My App"
        )


def test_get_app_dir_linux_xdg_config_home():
    with (
        patch("click.utils.WIN", False),
        patch("sys.platform", "linux"),
        patch.dict(os.environ, {"XDG_CONFIG_HOME": "/custom/config"}, clear=False),
    ):
        assert get_app_dir("My App") == os.path.join("/custom/config", "my-app")


def test_get_app_dir_windows_roaming_and_local():
    with (
        patch("click.utils.WIN", True),
        patch.dict(
            os.environ,
            {"APPDATA": "C:\\Roaming", "LOCALAPPDATA": "C:\\Local"},
            clear=False,
        ),
    ):
        assert get_app_dir("Foo", roaming=True) == os.path.join("C:\\Roaming", "Foo")
        assert get_app_dir("Foo", roaming=False) == os.path.join("C:\\Local", "Foo")
