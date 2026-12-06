import ast
from unittest.mock import patch
import pytest

from black.parsing import parse_ast


def test_parse_ast_valid_python_code():
    tree = parse_ast("x = 1\ny = x + 2\n")

    assert isinstance(tree, ast.Module)
    assert len(tree.body) == 2


def test_parse_ast_with_type_comments():
    code = "x = 1  # type: int\n"
    tree = parse_ast(code)

    assert isinstance(tree, ast.Module)


def test_parse_ast_empty_and_comments_only():
    empty_tree = parse_ast("")
    assert isinstance(empty_tree, ast.Module)
    assert empty_tree.body == []

    comment_tree = parse_ast("# just a comment\n")
    assert isinstance(comment_tree, ast.Module)
    assert comment_tree.body == []


def test_parse_ast_fallback_without_type_comments():
    expected_module = ast.Module(body=[], type_ignores=[])
    call_log = []

    def fake_parse_single(src, version, type_comments):
        call_log.append((version, type_comments))
        if type_comments:
            raise SyntaxError("bad type comment")
        return expected_module

    with patch("black.parsing._parse_single_version", side_effect=fake_parse_single):
        result = parse_ast("x = 1\n")

    assert result is expected_module
    assert any(tc is True for _, tc in call_log)
    assert any(tc is False for _, tc in call_log)


def test_parse_ast_syntax_error_preserves_first_error_message():
    with pytest.raises(SyntaxError) as exc_info:
        parse_ast("def broken(:\n    pass\n")

    assert str(exc_info.value) != ""


def test_parse_ast_invalid_input_type_raises_type_error():
    with pytest.raises(TypeError):
        parse_ast(None)  # type: ignore[arg-type]
