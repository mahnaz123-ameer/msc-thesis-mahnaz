import pytest

from black.handle_ipynb_magics import mask_cell
from black.report import NothingChanged


def test_valid_python_unchanged():
    src = "x = 1\nprint(x)"
    out, replacements = mask_cell(src)
    assert out == src
    assert replacements == []


def test_empty_string_unchanged():
    assert mask_cell("") == ("", [])


def test_comment_only_unchanged():
    src = "# just a comment"
    assert mask_cell(src) == (src, [])


def test_line_magic_masked():
    pytest.importorskip("IPython")
    src = "%matplotlib inline\n'foo'"
    out, replacements = mask_cell(src)
    assert "%matplotlib" not in out
    assert len(replacements) == 1
    assert replacements[0].src == "%matplotlib inline"
    assert replacements[0].mask in out
    assert len(replacements[0].mask) == len("%matplotlib inline")


def test_masked_output_is_valid_python():
    import ast

    pytest.importorskip("IPython")
    out, _ = mask_cell("%time x = 1\ny = 2")
    ast.parse(out)


def test_restoring_replacements_gives_original():
    pytest.importorskip("IPython")
    src = "%load_ext autoreload\nx = 1"
    out, replacements = mask_cell(src)
    for r in replacements:
        out = out.replace(r.mask, r.src)
    assert out == src


def test_shell_command_masked():
    pytest.importorskip("IPython")
    src = "!ls -la\nx = 1"
    out, replacements = mask_cell(src)
    assert "!ls" not in out
    assert any(r.src == "!ls -la" for r in replacements)


def test_assignment_magic_masked():
    pytest.importorskip("IPython")
    src = "files = !ls"
    out, replacements = mask_cell(src)
    assert out.startswith("files = ")
    assert len(replacements) == 1


def test_cell_magic_masked():
    pytest.importorskip("IPython")
    src = "%%time\nx = 1"
    out, replacements = mask_cell(src)
    assert "%%time" not in out
    assert any("%%time" in r.src for r in replacements)


def test_multiple_magics():
    pytest.importorskip("IPython")
    src = "%matplotlib inline\n%load_ext autoreload\nx = 1"
    out, replacements = mask_cell(src)
    assert len(replacements) == 2
    masks = [r.mask for r in replacements]
    assert len(set(masks)) == 2


def test_question_mark_help_raises_nothing_changed():
    pytest.importorskip("IPython")
    with pytest.raises(NothingChanged):
        mask_cell("obj?")


def test_multiline_magic_raises_nothing_changed():
    pytest.importorskip("IPython")
    with pytest.raises(NothingChanged):
        mask_cell("%time \\\n  x = 1")


def test_non_string_raises():
    with pytest.raises(TypeError):
        mask_cell(None)
