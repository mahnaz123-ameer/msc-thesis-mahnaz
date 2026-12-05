from unittest.mock import patch
import pytest
from httpx._main import print_help


def test_print_help_execution():
    """Test that print_help runs successfully and outputs the expected help content via Rich."""
    with patch("rich.console.Console.print") as mock_print:
        print_help()

        # Ensure the console print method was called multiple times for different lines/tables
        assert mock_print.called
        assert mock_print.call_count >= 3

        # Collect all text/objects printed to the console
        printed_arguments = [call.args for call in mock_print.call_codes if call.args]
        # Alternatively, check flat calls:
        all_args = [arg for call in mock_print.mock_calls for arg in call.args]

        # Verify key parts of the help message are present in the output arguments
        joined_args = str(all_args)
        assert "HTTPX" in joined_args
        assert "A next generation HTTP client." in joined_args
        assert "Usage:" in joined_args
        assert "--method" in joined_args
        assert "--help" in joined_args
        assert "--follow-redirects" in joined_args
