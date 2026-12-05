from unittest.mock import patch
import pytest

from rich.jupyter import print


@patch("rich.jupyter.get_console")
def test_print_normal_case(mock_get_console):
    """Test that print proxies arguments to the console's print method."""
    mock_console = mock_get_console.return_value

    print("Hello", "World", sep="-", end="!\n")

    mock_get_console.assert_called_once_with()
    mock_console.print.assert_called_once_with("Hello", "World", sep="-", end="!\n")


@patch("rich.jupyter.get_console")
def test_print_edge_case_no_args(mock_get_console):
    """Test print with no arguments."""
    mock_console = mock_get_console.return_value

    print()

    mock_get_console.assert_called_once_with()
    mock_console.print.assert_called_once_with()


@patch("rich.jupyter.get_console")
def test_print_invalid_arguments_forwarded(mock_get_console):
    """Test that unexpected or invalid arguments are still forwarded to the console.

    (Since print is a loose proxy, validation happens on the console side).
    """
    mock_console = mock_get_console.return_value
    mock_console.print.side_effect = TypeError("Invalid argument")

    with pytest.raises(TypeError, match="Invalid argument"):
        print(invalid_keyword="value")

    mock_get_console.assert_called_once_with()
    mock_console.print.assert_called_once_with(invalid_keyword="value")
