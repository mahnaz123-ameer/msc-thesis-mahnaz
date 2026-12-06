import ast

import pytest

from black.handle_ipynb_magics import replace_magics


def test_no_magics_unchanged():
    src = "x = 1\nprint(x)"
    out, replacements = replace_magics(src)
    assert out == src
    assert replacements == []


def test_empty_src():
    assert replace_magics("") == ("", [])


def test_run_line_magic_replaced():
    src = "get_ipython().run_line_magic('matplotlib', 'inline')\n'foo'"
    out, replacements = replace_magics(src)
    assert len(replacements) == 1
    assert replacements[0].src == "%matplotlib inline"
    lines = out.split("\n")
    assert lines[0] == replacements[0].mask
    assert lines[1] == "'foo'"


def test_mask_same_length_as_magic():
    src = "get_ipython().run_line_magic('matplotlib', 'inline')"
    _, replacements = replace_magics(src)
    assert len(replacements[0].mask) == len(replacements[0].src)


def test_output_is_valid_python():
    src = "get_ipython().run_line_magic('load_ext', 'autoreload')\nx = 1"
    out, _ = replace_magics(src)
    ast.parse(out)


def test_system_command_replaced():
    src = "get_ipython().system('ls -la')"
    out, replacements = replace_magics(src)
    assert len(replacements) == 1
    assert replacements[0].src == "!ls -la"


def test_getoutput_assignment_keeps_prefix():
    src = "files = get_ipython().getoutput('ls')"
    out, replacements = replace_magics(src)
    assert out.startswith("files = ")
    assert replacements[0].src == "!ls"
    assert out == "files = " + replacements[0].mask


def test_multiple_magics_unique_masks():
    src = (
        "get_ipython().run_line_magic('matplotlib', 'inline')\n"
        "get_ipython().run_line_magic('matplotlib', 'inline')"
    )
    out, replacements = replace_magics(src)
    assert len(replacements) == 2
    assert replacements[0].mask != replacements[1].mask


def test_restoring_gives_magic_source():
    src = "get_ipython().run_line_magic('time', 'x = 1')\ny = 2"
    out, replacements = replace_magics(src)
    for r in replacements:
        out = out.replace(r.mask, r.src)
    assert out == "%time x = 1\ny = 2"


def test_indented_magic_preserves_indent():
    src = "if True:\n    get_ipython().run_line_magic('time', 'x')"
    out, replacements = replace_magics(src)
    assert out.split("\n")[1] == "    " + replacements[0].mask


def test_invalid_python_raises_syntax_error():
    with pytest.raises(SyntaxError):
        replace_magics("%matplotlib inline")
