import ast
import sys
import warnings

import pytest

from black.parsing import parse_ast


LATEST = (3, sys.version_info[1])


def first_error_message(src):
    """The message parse_ast is expected to report for unparsable code."""
    try:
        ast.parse(src, "<unknown>", feature_version=LATEST, type_comments=True)
    except SyntaxError as e:
        return str(e)
    raise AssertionError("source unexpectedly parsed")


# ---------- Normal cases ----------

def test_returns_module():
    tree = parse_ast("x = 1\n")
    assert isinstance(tree, ast.Module)


def test_simple_assignment_structure():
    tree = parse_ast("x = 1")
    assert len(tree.body) == 1
    node = tree.body[0]
    assert isinstance(node, ast.Assign)
    assert node.targets[0].id == "x"
    assert node.value.value == 1


def test_matches_stdlib_parse():
    src = "def f(a, *, b=2):\n    return a + b\n\nclass C(Base):\n    pass\n"
    assert ast.dump(parse_ast(src)) == ast.dump(ast.parse(src))


def test_empty_source():
    tree = parse_ast("")
    assert isinstance(tree, ast.Module)
    assert tree.body == []


def test_whitespace_and_comments_only():
    assert parse_ast("\n\n# comment\n   \n").body == []


def test_no_trailing_newline_needed():
    assert isinstance(parse_ast("x = 1").body[0], ast.Assign)


def test_line_numbers_set():
    tree = parse_ast("x = 1\n\ny = 2\n")
    assert [n.lineno for n in tree.body] == [1, 3]


def test_unicode_source():
    tree = parse_ast("naïve = 'grüße'\n")
    assert tree.body[0].targets[0].id == "naïve"


def test_windows_line_endings():
    tree = parse_ast("x = 1\r\ny = 2\r\n")
    assert len(tree.body) == 2


# ---------- Modern syntax (latest version tried first) ----------

def test_match_statement():
    tree = parse_ast("match x:\n    case 1:\n        pass\n")
    assert isinstance(tree.body[0], ast.Match)


def test_walrus_operator():
    tree = parse_ast("if (n := 10) > 5:\n    pass\n")
    assert isinstance(tree.body[0].test.left, ast.NamedExpr)


def test_async_and_await():
    tree = parse_ast("async def f():\n    await g()\n")
    assert isinstance(tree.body[0], ast.AsyncFunctionDef)


def test_exception_groups():
    tree = parse_ast("try:\n    pass\nexcept* ValueError:\n    pass\n")
    assert isinstance(tree.body[0], ast.TryStar)


def test_positional_only_parameters():
    tree = parse_ast("def f(a, /, b): pass\n")
    assert len(tree.body[0].args.posonlyargs) == 1


def test_parenthesized_context_managers():
    tree = parse_ast("with (open(a) as f, open(b) as g):\n    pass\n")
    assert len(tree.body[0].items) == 2


@pytest.mark.skipif(sys.version_info < (3, 12), reason="PEP 695 needs Python 3.12+")
def test_type_parameter_syntax():
    tree = parse_ast("type X = int\ndef f[T](x: T) -> T: return x\n")
    assert isinstance(tree.body[0], ast.TypeAlias)
    assert len(tree.body[1].type_params) == 1


def test_top_level_await_is_accepted():
    tree = parse_ast("await x\n")
    assert isinstance(tree.body[0].value, ast.Await)


# ---------- Type comments ----------

def test_type_comment_on_assignment_is_kept():
    tree = parse_ast("x = []  # type: List[int]\n")
    assert tree.body[0].type_comment == "List[int]"


def test_function_type_comment_is_kept():
    tree = parse_ast("def f():  # type: () -> int\n    return 1\n")
    assert tree.body[0].type_comment == "() -> int"


def test_type_ignore_recorded():
    tree = parse_ast("x = 1  # type: ignore\n")
    assert len(tree.type_ignores) == 1
    assert tree.type_ignores[0].lineno == 1


def test_misplaced_type_comment_after_if_falls_back():
    tree = parse_ast("if x:  # type: int\n    pass\n")
    assert isinstance(tree.body[0], ast.If)


def test_misplaced_type_comment_after_class_falls_back():
    tree = parse_ast("class C:  # type: int\n    pass\n")
    assert isinstance(tree.body[0], ast.ClassDef)


def test_misplaced_type_comment_in_tuple_falls_back():
    tree = parse_ast("x = (1,  # type: int\n     2)\n")
    assert isinstance(tree.body[0].value, ast.Tuple)


def test_fallback_tree_has_no_type_comments():
    tree = parse_ast("x = []  # type: List[int]\nif x:  # type: int\n    pass\n")
    assert tree.body[0].type_comment is None
    assert tree.type_ignores == []


def test_fallback_tree_matches_parse_without_type_comments():
    src = "class C:  # type: int\n    pass\n"
    assert ast.dump(parse_ast(src)) == ast.dump(ast.parse(src, type_comments=False))


# ---------- Warnings are suppressed ----------

def test_invalid_escape_sequence_does_not_warn():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        parse_ast("x = '\\d'\n")
    assert not [w for w in caught if issubclass(w.category, (SyntaxWarning, DeprecationWarning))]


def test_is_literal_comparison_does_not_warn():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        parse_ast("y = 1 is 1\n")
    assert not [w for w in caught if issubclass(w.category, SyntaxWarning)]


def test_warnings_as_errors_do_not_break_parsing():
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        tree = parse_ast("x = '\\d'\n")
    assert isinstance(tree.body[0], ast.Assign)


# ---------- Errors ----------

def test_python2_print_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("print 'hello'\n")


def test_unclosed_paren_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("x = (")


def test_error_message_comes_from_latest_version_with_type_comments():
    src = "print 'hello'\n"
    with pytest.raises(SyntaxError) as info:
        parse_ast(src)
    assert str(info.value) == first_error_message(src)


def test_error_message_when_both_passes_fail():
    src = "if x:  # type: int\n    pass\nf(**)\n"
    with pytest.raises(SyntaxError) as info:
        parse_ast(src)
    assert str(info.value) == first_error_message(src)


def test_error_message_text():
    with pytest.raises(SyntaxError) as info:
        parse_ast("x = (")
    assert "was never closed" in str(info.value)


def test_raised_error_is_fresh_syntax_error():
    with pytest.raises(SyntaxError) as info:
        parse_ast("f(**)")
    # The re-raised error only carries the message, not position details.
    assert info.value.lineno is None
    assert info.value.args == (first_error_message("f(**)"),)


def test_async_as_identifier_is_rejected():
    with pytest.raises(SyntaxError):
        parse_ast("async = 1\n")


def test_null_byte_raises():
    with pytest.raises((SyntaxError, ValueError)):
        parse_ast("a\x00b")


def test_bad_indentation_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("def f():\nreturn 1\n")


def test_indentation_error_is_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("  x = 1\n")


# ---------- Invalid inputs ----------

def test_none_raises_type_error():
    with pytest.raises(TypeError):
        parse_ast(None)


def test_integer_raises_type_error():
    with pytest.raises(TypeError):
        parse_ast(42)


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        parse_ast()


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "src, node_type",
    [
        ("pass", ast.Pass),
        ("import os", ast.Import),
        ("from a import b", ast.ImportFrom),
        ("lambda: 0", ast.Expr),
        ("for i in x: pass", ast.For),
        ("while True: break", ast.While),
        ("del x", ast.Delete),
        ("x += 1", ast.AugAssign),
        ("x: int = 1", ast.AnnAssign),
        ("global g", ast.Global),
        ("assert x, 'msg'", ast.Assert),
        ("raise E from None", ast.Raise),
    ],
)
def test_statement_table(src, node_type):
    assert isinstance(parse_ast(src).body[0], node_type)


@pytest.mark.parametrize(
    "src",
    ["x = = 1", "def (): pass", "return return", "class:", "for in x: pass", "exec 'x'"],
)
def test_invalid_sources_raise(src):
    with pytest.raises(SyntaxError):
        parse_ast(src)
