from io import StringIO
import sys
from rich._timer import timer
import pytest


def test_timer_default_subject(capsys: pytest.CaptureFixture[str]) -> None:
    """Test timer with default subject prints to stdout."""
    with timer():
        pass
    
    captured = capsys.readouterr()
    assert "time elapsed" in captured.out
    assert "ms" in captured.out


def test_timer_custom_subject(capsys: pytest.CaptureFixture[str]) -> None:
    """Test timer with a custom subject prints the correct subject name."""
    with timer("operation"):
        pass
    
    captured = capsys.readouterr()
    assert "operation elapsed" in captured.out
    assert "ms" in captured.out


def test_timer_measures_time(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that the timer actually measures elapsed time and formats it properly."""
    import time
    
    with timer("sleep"):
        time.sleep(0.01)  # Sleep for 10ms
        
    captured = capsys.readouterr()
    output = captured.out.strip()
    
    # Verify the format matches "{subject} elapsed {elapsed_ms:.1f}ms"
    assert output.startswith("sleep elapsed ")
    assert output.endswith("ms")
    
    # Extract the numeric part and verify it's greater than 0
    try:
        time_str = output.replace("sleep elapsed ", "").replace("ms", "")
        elapsed_ms = float(time_str)
        assert elapsed_ms >= 0.0
    except ValueError:
        pytest.fail(f"Could not parse elapsed time from output: {output}")


def test_timer_exception_handling(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that the timer still prints elapsed time even if an exception occurs inside the block."""
    with pytest.raises(ValueError, match="test error"):
        with timer("error_block"):
            raise ValueError("test error")
            
    captured = capsys.readouterr()
    assert "error_block elapsed" in captured.out
    assert "ms" in captured.out
