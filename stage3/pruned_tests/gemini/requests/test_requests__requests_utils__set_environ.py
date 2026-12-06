import os
from unittest.mock import patch
import pytest
from requests.utils import set_environ


def test_set_environ_restores_existing_value():
    with patch.dict(os.environ, {"TEST_REQ_VAR": "old"}, clear=False):
        with set_environ("TEST_REQ_VAR", "new"):
            assert os.environ["TEST_REQ_VAR"] == "new"
        assert os.environ["TEST_REQ_VAR"] == "old"


def test_set_environ_deletes_new_var_on_exit():
    env = {}
    with patch.dict(os.environ, env, clear=True):
        with set_environ("TEMP_VAR", "val"):
            assert os.environ["TEMP_VAR"] == "val"
        assert "TEMP_VAR" not in os.environ


def test_set_environ_none_value_is_noop():
    with patch.dict(os.environ, {"TEST_REQ_VAR": "keep"}, clear=False):
        with set_environ("TEST_REQ_VAR", None):
            assert os.environ["TEST_REQ_VAR"] == "keep"
        assert os.environ["TEST_REQ_VAR"] == "keep"


def test_set_environ_restores_on_exception():
    with patch.dict(os.environ, {"TEST_REQ_VAR": "before"}, clear=False):
        with pytest.raises(RuntimeError):
            with set_environ("TEST_REQ_VAR", "during"):
                assert os.environ["TEST_REQ_VAR"] == "during"
                raise RuntimeError("boom")
        assert os.environ["TEST_REQ_VAR"] == "before"
