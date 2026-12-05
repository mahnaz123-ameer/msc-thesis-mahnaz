from unittest.mock import patch
import pytest
from rich._extension import load_ipython_extension


@patch("rich._extension.tr_install")
@patch("rich._extension.install")
def test_load_ipython_extension_normal(mock_install, mock_tr_install):
    """Test normal execution with a dummy IPython instance."""
    # Dummy object to represent the IPython instance
    class DummyIPython:
        pass

    ip = DummyIPython()
    
    # Call the function
    load_ipython_extension(ip)

    # Verify that both install functions were called exactly once
    mock_install.assert_called_once()
    mock_tr_install.assert_called_once()


@patch("rich._extension.tr_install")
@patch("rich._extension.install")
def test_load_ipython_extension_edge_case_none(mock_install, mock_tr_install):
    """Test passing None as the IPython argument (edge case)."""
    # The function type annotation says Any, so passing None should still execute without errors
    load_ipython_extension(None)

    mock_install.assert_called_once()
    mock_tr_install.assert_called_once()


@patch("rich._extension.tr_install")
@patch("rich._extension.install")
def test_load_ipython_extension_invalid_type(mock_install, mock_tr_install):
    """Test passing an invalid/unexpected type (e.g., an integer) as the IPython argument."""
    # Since the function doesn't actually interact with the 'ip' argument, 
    # it should still successfully call the install hooks.
    load_ipython_extension(12345)

    mock_install.assert_called_once()
    mock_tr_install.assert_called_once()
