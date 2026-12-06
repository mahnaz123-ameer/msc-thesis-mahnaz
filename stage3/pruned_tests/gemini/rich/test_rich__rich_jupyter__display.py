import sys
from types import ModuleType
import pytest
from rich.jupyter import display
from rich.segment import Segment


def test_display_with_ipython(monkeypatch):
    """Test that display correctly calls IPython.display when IPython is available."""
    rendered_objects = []

    # Mock the IPython.display module
    mock_ipython_display_module = ModuleType("IPython.display")
    mock_ipython_display_module.display = lambda obj: rendered_objects.append(obj)

    # Insert the mock into sys.modules
    monkeypatch.setitem(sys.modules, "IPython.display", mock_ipython_display_module)

    segments = [Segment("Hello "), Segment("World!")]
    text = "Hello World!"

    display(segments, text)

    assert len(rendered_objects) == 1
    jupyter_renderable = rendered_objects[0]
    # Verify it wrapped the correct text / HTML
    assert jupyter_renderable.text == text


def test_display_without_ipython(monkeypatch):
    """Test that display handles missing IPython gracefully (no exception raised)."""
    # Force IPython.display to not be found by removing it from sys.modules
    # and raising ModuleNotFoundError if attempted to be imported.
    monkeypatch.delitem(sys.modules, "IPython.display", raising=False)

    class MissingModuleFinder:
        def find_spec(self, fullname, path, target=None):
            if fullname == "IPython.display" or fullname.startswith("IPython"):
                raise ModuleNotFoundError()
            return None

    sys.meta_path.insert(0, MissingModuleFinder())

    try:
        segments = [Segment("Test")]
        text = "Test"
        # Should not raise ModuleNotFoundError
        display(segments, text)
    finally:
        sys.meta_path.pop(0)


def test_display_edge_cases():
    """Test display with empty segments and empty text."""
    # Since IPython might or might not be installed in the test environment,
    # we can run this to ensure it doesn't crash on edge case inputs.
    segments = []
    text = ""
    # Should execute without throwing errors regardless of environment
    display(segments, text)
