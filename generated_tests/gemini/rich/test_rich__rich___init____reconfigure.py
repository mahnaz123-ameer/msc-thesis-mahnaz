import pytest
from rich import reconfigure
from rich import get_console


def test_reconfigure_basic():
    """Test that reconfigure updates the global console attributes."""
    original_console = get_console()
    
    # Reconfigure with specific options, e.g., width=120
    reconfigure(width=120)
    
    current_console = get_console()
    # The console instance itself might be updated via __dict__ mutation
    assert current_console.width == 120
    
    # Clean up / reset to default-ish state
    reconfigure()


def test_reconfigure_invalid_argument():
    """Test that reconfigure raises an exception for invalid console arguments."""
    with pytest.raises(TypeError):
        reconfigure(invalid_argument_that_does_not_exist=True)


def test_reconfigure_edge_case_arguments():
    """Test reconfigure with edge case arguments like width=0 or extreme values."""
    # Depending on Console implementation, width=0 or negative might raise ValueError or be handled.
    # Let's test with a valid edge case like color_system=None
    reconfigure(color_system=None)
    current_console = get_console()
    assert current_console.color_system is None

    # Reset
    reconfigure()
