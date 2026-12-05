import pytest

from black.nodes import syms
from blib2to3.pytree import Leaf, Node
from black.mode import TargetVersion
from black.parsing import InvalidInput

from black.parsing import lib2to3_parse


# ---------- Normal cases ----------

def test_simple_assignment_returns_node():
    tree = lib2to3_parse("x = 1\n")
    assert isinstance(tree, Node)
    assert tree.type == syms.file_input


def test_round_trip_preserves_source():
    src = "def f(a, b):\n    return a + b\n"
    assert str(lib2to3_parse(src)) == src


def test_missing_trailing_newline_is_added():
    assert str(lib2to3_parse("x = 1")) == "x = 1\n"


def test_existing_trailing_newline_not_duplicated():
    assert str(lib2to3_parse("x = 1\n")) == "x = 1\n"


def test_multiple_trailing_newlines_preserved():
    assert str(lib2to3_parse("x=1\n\n\n")) == "x=1\n\n\n"


def test_comments_preserved():
    src = "# header\nx = 1  # trailing\n"
    assert str(lib2to3_parse(src)) == src


def test_windows_line_endings_preserved():
    assert str(lib2to3_parse("x=1\r\n")) == "x=1\r\n"


def test_unicode_source():
    src = "naïve = 'grüße'\n"
    assert str(lib2to3_parse(src)) == src


def test_class_and_decorators():
    src = "@dec\nclass C:\n    @property\n    def p(self):\n        return 1\n"
    assert str(lib2to3_parse(src)) == src


def test_result_has_children():
    tree = lib2to3_parse("x = 1\ny = 2\n")
    assert len(tree.children) >= 2


def test_default_target_versions_is_empty():
    assert str(lib2to3_parse("x = 1\n")) == str(lib2to3_parse("x = 1\n", ()))


# ---------- Empty input ----------

def test_empty_string_parses():
    tree = lib2to3_parse("")
    assert isinstance(tree, Node)
    assert str(tree) == "\n"


def test_only_newline_parses():
    assert str(lib2to3_parse("\n")) == "\n"


def test_only_comment_parses():
    assert str(lib2to3_parse("# just a comment")) == "# just a comment\n"


def test_result_is_never_a_bare_leaf():
    for src in ["", "\n", "x", "pass", "# c"]:
        tree = lib2to3_parse(src)
        assert isinstance(tree, Node)
        assert not isinstance(tree, Leaf)
        assert tree.type == syms.file_input


# ---------- Target versions ----------

def test_match_statement_without_targets():
    src = "match x:\n    case 1:\n        pass\n"
    assert str(lib2to3_parse(src)) == src


def test_match_statement_with_py310():
    src = "match x:\n    case 1:\n        pass\n"
    assert str(lib2to3_parse(src, {TargetVersion.PY310})) == src


def test_match_statement_with_py36_fails():
    src = "match x:\n    case 1:\n        pass\n"
    with pytest.raises(InvalidInput):
        lib2to3_parse(src, {TargetVersion.PY36})


def test_match_as_identifier_with_old_targets():
    src = "match = 1\n"
    assert str(lib2to3_parse(src, {TargetVersion.PY36})) == src


def test_async_def_with_py38():
    src = "async def f():\n    await g()\n"
    assert str(lib2to3_parse(src, {TargetVersion.PY38})) == src


@pytest.mark.parametrize("targets", [
    [TargetVersion.PY38],
    (TargetVersion.PY38,),
    {TargetVersion.PY38},
    frozenset({TargetVersion.PY38}),
])
def test_target_versions_accept_any_collection(targets):
    assert str(lib2to3_parse("x = 1\n", targets)) == "x = 1\n"


def test_all_target_versions():
    assert str(lib2to3_parse("x = 1\n", set(TargetVersion))) == "x = 1\n"


# ---------- Error reporting ----------

def test_invalid_syntax_raises_invalid_input():
    with pytest.raises(InvalidInput):
        lib2to3_parse("print 'hi'\n")


def test_invalid_input_is_value_error():
    with pytest.raises(ValueError):
        lib2to3_parse("def f(:\n    pass\n")


def test_parse_error_message_format():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'hi'")
    assert str(info.value) == (
        "cannot parse: 1:6\n"
        "    print 'hi'\n"
        "         ^\n"
        "ParseError: bad input"
    )


def test_parse_error_attributes():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'hi'")
    err = info.value
    assert err.lineno == 1
    assert err.column == 6
    assert err.context == "cannot parse"
    assert err.details == "\n    print 'hi'\n         ^\nParseError: bad input"


def test_error_message_is_context_position_and_details():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("f(**)")
    err = info.value
    assert str(err) == f"{err.context}: {err.lineno}:{err.column}{err.details}"


def test_error_on_second_line():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("if x:\npass")
    err = info.value
    assert err.lineno == 2
    assert err.column == 0
    assert "\n    pass\n" in str(err)


def test_caret_position_matches_column():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("x = 1 +")
    err = info.value
    caret_line = err.details.splitlines()[2]
    assert caret_line == "    " + " " * (err.column - 1) + "^"


def test_token_error_message_format():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("x = (")
    assert str(info.value) == (
        "cannot parse: 1:5\n"
        "    x = (\n"
        "        ^\n"
        "TokenError: Unexpected EOF in multi-line statement"
    )


def test_token_error_attributes():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("x = (\n  1,\n")
    err = info.value
    assert (err.lineno, err.column) == (2, 4)
    assert err.details.endswith("TokenError: Unexpected EOF in multi-line statement")


def test_unterminated_triple_quoted_string():
    with pytest.raises(InvalidInput, match="TokenError"):
        lib2to3_parse("x = '''abc")


def test_missing_line_placeholder_for_parse_error():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("def f():\n")
    err = info.value
    assert err.lineno == 2
    assert "<line number missing in source>" in str(err)


def test_missing_line_placeholder_after_continuation():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("x = \\\n")
    assert "<line number missing in source>" in str(info.value)


def test_error_with_column_zero_has_caret_at_indent():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("if x:\npass")
    assert info.value.details.splitlines()[2] == "    ^"


def test_error_context_mentions_single_target():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'x'", {TargetVersion.PY36})
    assert info.value.context == "cannot parse for target version Python 3.6"
    assert str(info.value).startswith("cannot parse for target version Python 3.6: 1:6")


def test_error_context_mentions_latest_target():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'x'", [TargetVersion.PY36, TargetVersion.PY38])
    assert info.value.context == "cannot parse for target version Python 3.8"


def test_error_context_two_digit_minor_version():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'x'", {TargetVersion.PY37, TargetVersion.PY310})
    assert info.value.context == "cannot parse for target version Python 3.10"


def test_error_context_without_targets():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'x'")
    assert info.value.context == "cannot parse"


def test_error_has_no_explicit_cause():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'x'")
    assert info.value.__cause__ is None


def test_error_args_contain_all_fields():
    with pytest.raises(InvalidInput) as info:
        lib2to3_parse("print 'x'")
    err = info.value
    assert err.args == (str(err), err.lineno, err.column, err.context, err.details)


def test_inconsistent_indentation_fails():
    with pytest.raises(InvalidInput):
        lib2to3_parse("\tif x:\n  pass\n\tpass")


# ---------- Invalid inputs ----------

def test_none_source_raises():
    with pytest.raises((AttributeError, TypeError)):
        lib2to3_parse(None)


def test_bytes_source_raises_type_error():
    with pytest.raises(TypeError):
        lib2to3_parse(b"x = 1\n")


def test_integer_source_raises():
    with pytest.raises((AttributeError, TypeError)):
        lib2to3_parse(5)


def test_none_target_versions_raises_type_error():
    with pytest.raises(TypeError):
        lib2to3_parse("x = 1\n", None)


def test_string_target_versions_raise():
    with pytest.raises((KeyError, TypeError, AttributeError)):
        lib2to3_parse("x = 1\n", ["PY36"])


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        lib2to3_parse()


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "src",
    [
        "x = 1",
        "def f(*, a=1, **kw): pass",
        "lambda: (yield)",
        "f'{x!r:>10}'",
        "with a as b, c as d: pass",
        "try:\n    pass\nexcept* ValueError:\n    pass",
        "x: int = 1",
        "print(*args, sep='')",
    ],
)
def test_valid_sources_round_trip(src):
    assert str(lib2to3_parse(src)) == src + "\n"


@pytest.mark.parametrize(
    "src",
    ["x = = 1", "def (): pass", "return return", "class:", "for in x: pass"],
)
def test_invalid_sources_raise(src):
    with pytest.raises(InvalidInput):
        lib2to3_parse(src)
