import pytest

from black.handle_ipynb_magics import replace_cell_magics


def test_no_cell_magic_returns_source_unchanged():
    src = "x = 1\nprint(x)\n"
    new_src, replacements = replace_cell_magics(src)
    assert new_src == src
    assert replacements == []


def test_empty_source():
    new_src, replacements = replace_cell_magics("")
    assert new_src == ""
    assert replacements == []


def test_cell_magic_replaced_with_token():
    src = "get_ipython().run_cell_magic('t', '-n1', 'ls =!ls\\n')\n"
    new_src, replacements = replace_cell_magics(src)
    assert len(replacements) == 1
    rep = replacements[0]
    assert rep.src == "%%t -n1"
    assert new_src == f"{rep.mask}\nls =!ls\n"


def test_mask_not_present_in_original_source():
    src = "get_ipython().run_cell_magic('time', '', 'x = 1\\n')\n"
    new_src, replacements = replace_cell_magics(src)
    rep = replacements[0]
    assert rep.mask not in src
    assert new_src.startswith(rep.mask)
    assert new_src.endswith("x = 1\n")


def test_cell_magic_without_params():
    src = "get_ipython().run_cell_magic('capture', '', 'print(1)\\n')\n"
    new_src, replacements = replace_cell_magics(src)
    assert replacements[0].src == "%%capture"
    assert "print(1)" in new_src


def test_regular_line_magic_not_treated_as_cell_magic():
    src = "get_ipython().run_line_magic('time', 'x = 1')\n"
    new_src, replacements = replace_cell_magics(src)
    assert new_src == src
    assert replacements == []


def test_returns_tuple_of_str_and_list():
    result = replace_cell_magics("a = 1\n")
    assert isinstance(result, tuple)
    assert isinstance(result[0], str)
    assert isinstance(result[1], list)


def test_invalid_python_raises_syntax_error():
    with pytest.raises(SyntaxError):
        replace_cell_magics("def (:\n")


def test_non_string_raises():
    with pytest.raises(TypeError):
        replace_cell_magics(None)
