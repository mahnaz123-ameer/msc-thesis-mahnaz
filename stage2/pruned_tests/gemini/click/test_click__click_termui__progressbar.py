import io
import sys
import pytest
from click.termui import progressbar


def test_progressbar_normal_iteration():
    """Test normal iteration over a range of items."""
    items = [1, 2, 3]
    file = io.StringIO()
    
    with progressbar(items, file=file, show_eta=False) as bar:
        for x in bar:
            pass
            
    output = file.getvalue()
    assert output != ""


def test_progressbar_with_length():
    """Test progressbar initialized with an explicit length instead of an iterable."""
    file = io.StringIO()
    
    with progressbar(length=5, file=file, show_eta=False) as bar:
        for _ in range(5):
            bar.update(1)
            
    output = file.getvalue()
    assert output != ""


def test_progressbar_hidden():
    """Test progressbar with hidden=True produces no output."""
    items = [1, 2, 3]
    file = io.StringIO()
    
    with progressbar(items, hidden=True, file=file) as bar:
        for _ in bar:
            pass
            
    output = file.getvalue()
    assert output == ""


def test_progressbar_custom_formatting():
    """Test progressbar with custom fill_char, empty_char, and label."""
    items = [1, 2]
    file = io.StringIO()
    
    with progressbar(
        items,
        label="Processing",
        fill_char="=",
        empty_char=".",
        width=10,
        file=file,
        show_eta=False,
    ) as bar:
        for _ in bar:
            pass
            
    output = file.getvalue()
    assert "Processing" in output


def test_progressbar_empty_iterable():
    """Test progressbar with an empty iterable."""
    items = []
    file = io.StringIO()
    
    with progressbar(items, file=file) as bar:
        for _ in bar:
            pass
            
    output = file.getvalue()
    assert output != ""


def test_progressbar_invalid_arguments():
    """Test that providing neither iterable nor length raises an appropriate error."""
    with pytest.raises(TypeError):
        # progressbar requires either an iterable (first positional) or length (keyword)
        progressbar()


def test_progressbar_manual_update():
    """Test manual updating of the progress bar."""
    file = io.StringIO()
    
    with progressbar(length=10, file=file, show_eta=False) as bar:
        bar.update(5)
        bar.update(5)
        
    output = file.getvalue()
    assert output != ""
