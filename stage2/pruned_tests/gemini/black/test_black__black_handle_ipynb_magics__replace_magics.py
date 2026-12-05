import pytest
from black.handle_ipynb_magics import replace_magics


def test_replace_magics_no_magics():
    src = "x = 1\ny = 2"
    new_src, replacements = replace_magics(src)
    assert new_src == src
    assert replacements == []


def test_replace_magics_line_magic():
    src = "get_ipython().run_line_magic('matplotlib', 'inline')\nx = 1"
    new_src, replacements = replace_magics(src)
    assert len(replacements) == 1
    assert replacements[0].src == "%matplotlib inline"
    assert new_src.splitlines()[0] == replacements[0].mask
    assert new_src.splitlines()[1] == "x = 1"


def test_replace_magics_preserves_indentation_and_unicode():
    src = "if True:\n    # café\n    get_ipython().run_line_magic('time', 'x = 1')"
    new_src, replacements = replace_magics(src)
    assert len(replacements) == 1
    assert new_src.splitlines()[2].startswith("    ")
    assert replacements[0].mask in new_src


def test_replace_magics_syntax_error_raises():
    with pytest.raises(SyntaxError):
        replace_magics("def broken(:")
