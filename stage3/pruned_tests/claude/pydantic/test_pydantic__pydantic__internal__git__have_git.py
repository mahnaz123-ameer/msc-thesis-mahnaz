import subprocess
from unittest import mock

import pytest

from pydantic._internal._git import have_git


def test_returns_bool():
    assert isinstance(have_git(), bool)


def test_returns_true_when_git_runs():
    with mock.patch('subprocess.check_output', return_value=b'usage: git') as m:
        assert have_git() is True
    m.assert_called_once_with(['git', '--help'])


def test_returns_false_on_called_process_error():
    err = subprocess.CalledProcessError(1, ['git', '--help'])
    with mock.patch('subprocess.check_output', side_effect=err):
        assert have_git() is False


def test_returns_false_on_file_not_found():
    with mock.patch('subprocess.check_output', side_effect=FileNotFoundError()):
        assert have_git() is False


def test_returns_false_on_permission_error():
    with mock.patch('subprocess.check_output', side_effect=PermissionError()):
        assert have_git() is False


def test_returns_false_on_generic_oserror():
    with mock.patch('subprocess.check_output', side_effect=OSError('boom')):
        assert have_git() is False


def test_other_exceptions_propagate():
    with mock.patch('subprocess.check_output', side_effect=ValueError('bad')):
        with pytest.raises(ValueError):
            have_git()


def test_empty_output_still_true():
    with mock.patch('subprocess.check_output', return_value=b''):
        assert have_git() is True
