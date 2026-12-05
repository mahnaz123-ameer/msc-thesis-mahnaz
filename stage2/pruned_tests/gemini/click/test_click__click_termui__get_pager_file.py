import pytest
from unittest.mock import patch
from click.termui import get_pager_file


def test_get_pager_file_default_color():
    """Test get_pager_file with default color (None)."""
    with patch("click.termui.resolve_color_default", return_value=False) as mock_resolve, \
         patch("click.termui._termui_impl.get_pager_file") as mock_get_pager:
        
        get_pager_file(None)
        
        mock_resolve.assert_called_once_with(None)
        mock_get_pager.assert_called_once_with(color=False)


def test_get_pager_file_color_true():
    """Test get_pager_file with color explicitly set to True."""
    with patch("click.termui.resolve_color_default", return_value=True) as mock_resolve, \
         patch("click.termui._termui_impl.get_pager_file") as mock_get_pager:
        
        get_pager_file(True)
        
        mock_resolve.assert_called_once_with(True)
        mock_get_pager.assert_called_once_with(color=True)


def test_get_pager_file_color_false():
    """Test get_pager_file with color explicitly set to False."""
    with patch("click.termui.resolve_color_default", return_value=False) as mock_resolve, \
         patch("click.termui._termui_impl.get_pager_file") as mock_get_pager:
        
        get_pager_file(False)
        
        mock_resolve.assert_called_once_with(False)
        mock_get_pager.assert_called_once_with(color=False)


def test_get_pager_file_no_arguments():
    """Test get_pager_file called with no arguments (default parameter value)."""
    with patch("click.termui.resolve_color_default", return_value=None) as mock_resolve, \
         patch("click.termui._termui_impl.get_pager_file") as mock_get_pager:
        
        get_pager_file()
        
        mock_resolve.assert_called_once_with(None)
        mock_get_pager.assert_called_once_with(color=None)
