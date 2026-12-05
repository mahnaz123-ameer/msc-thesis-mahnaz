import ast
import pytest
from black.handle_ipynb_magics import replace_cell_magics


def test_no_cell_magic():
    """Test source code without any cell magic remains unchanged."""
    src = "print('hello world')\nx = 1\n"
    new_src, replacements = replace_cell_magics(src)
    assert new_src == src
    assert replacements == []


def test_with_cell_magic():
    """Test source code with a standard IPython cell magic."""
    # After IPython's TransformerManager().transform_cell, cell magics look like this:
    src = "get_ipython().run_cell_magic('time', '-n1', 'x = [i for i in range(10)]\\n')\n"
    new_src, replacements = replace_cell_magics(src)

    # It should replace the run_cell_magic call with a token and the body
    assert len(replacements) == 1
    assert "x = [i for i in range(10)]" in new_src
    assert "get_ipython().run_cell_magic" not in new_src
    assert replacements[0].src == "get_ipython().run_cell_magic('time', '-n1', 'x = [i for i in range(10)]\\n')"
    assert replacements[0].mask.endswith(".")


def test_multiple_statements_no_magic():
    """Test code with multiple statements and no magic."""
    src = "import math\n\ndef foo():\n    return math.pi\n"
    new_src, replacements = replace_cell_magics(src)
    assert new_src == src
    assert replacements == []


def test_invalid_syntax():
    """Test that invalid Python syntax raises a SyntaxError via ast.parse."""
    src = "def foo(\n"  # incomplete function definition
    with pytest.raises(SyntaxError):
        replace_cell_magics(src)


def test_empty_string():
    """Test empty string input."""
    src = ""
    new_src, replacements = replace_cell_magics(src)
    assert new_src == ""
    assert replacements == []
