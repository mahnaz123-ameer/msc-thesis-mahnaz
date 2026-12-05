from unittest.mock import patch
import pytest

from black.output import err


@pytest.fixture
def mock_err_impl():
    with patch("black.output._err") as mock:
        yield mock


def test_err_default_arguments(mock_err_impl):
    err("test message")
    mock_err_impl.assert_called_once_with("test message", nl=True)


def test_err_none_message(mock_err_impl):
    err(None)
    mock_err_impl.assert_called_once_with(None, nl=True)


def test_err_no_message(mock_err_impl):
    err()
    mock_err_impl.assert_called_once_with(None, nl=True)


def test_err_nl_false(mock_err_impl):
    err("no newline", nl=False)
    mock_err_impl.assert_called_once_with("no newline", nl=False)


def test_err_nl_true(mock_err_impl):
    err("with newline", nl=True)
    mock_err_impl.assert_called_once_with("with newline", nl=True)


def test_err_with_styles(mock_err_impl):
    err("styled message", fg="red", bold=True)
    mock_err_impl.assert_called_once_with(
        "styled message", nl=True, fg="red", bold=True
    )


def test_err_with_styles_and_nl_false(mock_err_impl):
    err("styled message", nl=False, fg="blue", underline=True)
    mock_err_impl.assert_called_once_with(
        "styled message", nl=False, fg="blue", underline=True
    )
