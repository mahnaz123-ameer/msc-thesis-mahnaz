import os
import sys
import types
from unittest.mock import patch
from flask.cli import load_dotenv


def test_load_dotenv_missing_python_dotenv_returns_false():
    with (
        patch.dict(sys.modules, {"dotenv": None}),
        patch("os.path.isfile", return_value=False),
        patch("click.secho") as mock_secho,
    ):
        assert load_dotenv() is False
        mock_secho.assert_not_called()

        assert load_dotenv(path="custom.env") is False
        mock_secho.assert_called_once()


def test_load_dotenv_precedence_and_existing_env():
    fake_dotenv = types.ModuleType("dotenv")
    fake_dotenv.find_dotenv = lambda name, usecwd=True: f"/dir/{name}"

    def fake_values(p, encoding="utf-8"):
        if p == "/dir/.flaskenv":
            return {"A": "from_flaskenv", "B": "from_flaskenv", "NONE_VAL": None}
        if p == "/dir/.env":
            return {"B": "from_env", "C": "from_env"}
        if p == "custom.env":
            return {"C": "from_custom", "EXISTING": "should_not_override"}
        return {}

    fake_dotenv.dotenv_values = fake_values
    env = {"EXISTING": "original"}

    with (
        patch.dict(sys.modules, {"dotenv": fake_dotenv}),
        patch.dict(os.environ, env, clear=True),
        patch("os.path.isfile", side_effect=lambda p: p == "custom.env"),
    ):
        res = load_dotenv(path="custom.env", load_defaults=True)
        assert res is True
        assert os.environ["A"] == "from_flaskenv"
        assert os.environ["B"] == "from_env"
        assert os.environ["C"] == "from_custom"
        assert os.environ["EXISTING"] == "original"
        assert "NONE_VAL" not in os.environ


def test_load_dotenv_load_defaults_false_and_empty_data():
    fake_dotenv = types.ModuleType("dotenv")
    fake_dotenv.find_dotenv = lambda name, usecwd=True: f"/dir/{name}"
    fake_dotenv.dotenv_values = lambda p, encoding="utf-8": {"SHOULD_NOT_LOAD": "1"}

    with (
        patch.dict(sys.modules, {"dotenv": fake_dotenv}),
        patch.dict(os.environ, {}, clear=True),
        patch("os.path.isfile", return_value=False),
    ):
        assert load_dotenv(path="missing.env", load_defaults=False) is False
        assert "SHOULD_NOT_LOAD" not in os.environ
