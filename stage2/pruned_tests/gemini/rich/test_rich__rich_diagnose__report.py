from rich.diagnose import report

def test_report_basic(capsys):
    """Test that report executes without error and produces output."""
    # Since report() prints directly to a Console, we can invoke it and check captured output.
    # We don't need to pass any arguments since it takes none.
    try:
        report()
    except Exception as e:
        assert False, f"report() raised an exception: {e}"

    captured = capsys.readouterr()
    # Verify that some expected diagnostic details appear in the output
    assert "Environment Variables" in captured.out or len(captured.out) > 0
