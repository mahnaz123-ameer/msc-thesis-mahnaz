import ast

import pytest

from black.parsing import parse_ast


def test_parse_simple_assignment():
    result = parse_ast("x = 10")

    assert isinstance(result, ast.Module)
    assert isinstance(result.body[0], ast.Assign)


def test_parse_multiple_assignments():
    result = parse_ast("x = 1\ny = 2\nz = 3")

    assert len(result.body) == 3
    assert all(isinstance(node, ast.Assign) for node in result.body)


def test_parse_function_definition():
    result = parse_ast("def greet():\n    return 'hello'")

    assert isinstance(result.body[0], ast.FunctionDef)
    assert result.body[0].name == "greet"


def test_parse_function_with_arguments():
    result = parse_ast("def add(a, b):\n    return a + b")

    function = result.body[0]
    assert isinstance(function, ast.FunctionDef)
    assert len(function.args.args) == 2


def test_parse_class_definition():
    result = parse_ast("class Example:\n    pass")

    assert isinstance(result.body[0], ast.ClassDef)
    assert result.body[0].name == "Example"


def test_parse_import_statement():
    result = parse_ast("import os\nfrom sys import argv")

    assert isinstance(result.body[0], ast.Import)
    assert isinstance(result.body[1], ast.ImportFrom)


def test_parse_if_statement():
    result = parse_ast("if x > 0:\n    y = 1\nelse:\n    y = 0")

    assert isinstance(result.body[0], ast.If)


def test_parse_for_loop():
    result = parse_ast("for i in range(5):\n    print(i)")

    assert isinstance(result.body[0], ast.For)


def test_parse_while_loop():
    result = parse_ast("while x < 10:\n    x += 1")

    assert isinstance(result.body[0], ast.While)


def test_parse_list_comprehension():
    result = parse_ast("squares = [x * x for x in range(5)]")

    assignment = result.body[0]
    assert isinstance(assignment.value, ast.ListComp)


def test_parse_dictionary_comprehension():
    result = parse_ast("values = {x: x * x for x in range(5)}")

    assert isinstance(result.body[0].value, ast.DictComp)


def test_parse_lambda_expression():
    result = parse_ast("double = lambda x: x * 2")

    assert isinstance(result.body[0].value, ast.Lambda)


def test_parse_decorated_function():
    source = "@staticmethod\ndef example():\n    pass"

    result = parse_ast(source)

    assert isinstance(result.body[0], ast.FunctionDef)
    assert len(result.body[0].decorator_list) == 1


def test_parse_async_function():
    result = parse_ast("async def fetch():\n    await operation()")

    assert isinstance(result.body[0], ast.AsyncFunctionDef)


def test_parse_async_for_loop():
    source = "async def process():\n    async for item in items:\n        pass"

    result = parse_ast(source)

    assert isinstance(result.body[0].body[0], ast.AsyncFor)


def test_parse_async_with_statement():
    source = "async def process():\n    async with manager:\n        pass"

    result = parse_ast(source)

    assert isinstance(result.body[0].body[0], ast.AsyncWith)


def test_parse_match_statement():
    source = "match value:\n    case 1:\n        result = 'one'"

    result = parse_ast(source)

    assert isinstance(result.body[0], ast.Match)


def test_parse_type_comments():
    source = "x = 1  # type: int"

    result = parse_ast(source)

    assert isinstance(result, ast.Module)
    assert result.type_ignores == []


def test_parse_function_type_comments():
    source = "def add(a, b):  # type: (int, int) -> int\n    return a + b"

    result = parse_ast(source)

    assert isinstance(result.body[0], ast.FunctionDef)
    assert result.body[0].type_comment == "(int, int) -> int"


def test_parse_type_ignore_comment():
    source = "x = unknown  # type: ignore"

    result = parse_ast(source)

    assert isinstance(result, ast.Module)
    assert len(result.type_ignores) == 1


def test_parse_multiline_string():
    source = 'message = """hello\nworld"""'

    result = parse_ast(source)

    assert isinstance(result.body[0].value, ast.Constant)
    assert result.body[0].value.value == "hello\nworld"


def test_parse_unicode_identifiers():
    result = parse_ast("café = 'hello'")

    assert isinstance(result.body[0], ast.Assign)
    assert result.body[0].targets[0].id == "café"


def test_parse_comments_only():
    result = parse_ast("# just a comment")

    assert isinstance(result, ast.Module)
    assert result.body == []


def test_parse_empty_source():
    result = parse_ast("")

    assert isinstance(result, ast.Module)
    assert result.body == []


def test_parse_whitespace_only_source():
    result = parse_ast("   \n\t\n")

    assert isinstance(result, ast.Module)
    assert result.body == []


def test_parse_source_with_trailing_newline():
    result = parse_ast("x = 1\n")

    assert isinstance(result, ast.Module)
    assert len(result.body) == 1


def test_parse_source_without_trailing_newline():
    result = parse_ast("x = 1")

    assert isinstance(result, ast.Module)
    assert len(result.body) == 1


def test_parse_nested_function():
    source = "def outer():\n    def inner():\n        return 1\n    return inner()"

    result = parse_ast(source)

    assert isinstance(result.body[0].body[0], ast.FunctionDef)


def test_parse_try_except_statement():
    source = "try:\n    operation()\nexcept ValueError:\n    pass"

    result = parse_ast(source)

    assert isinstance(result.body[0], ast.Try)


def test_parse_with_statement():
    result = parse_ast("with open('file.txt') as f:\n    data = f.read()")

    assert isinstance(result.body[0], ast.With)


def test_parse_f_string():
    result = parse_ast("name = 'Alice'\nmessage = f'Hello {name}'")

    assert isinstance(result.body[1].value, ast.JoinedStr)


def test_parse_walrus_operator():
    result = parse_ast("if (n := len(items)) > 0:\n    print(n)")

    assert isinstance(result.body[0], ast.If)
    assert isinstance(result.body[0].test, ast.Compare)


def test_parse_union_type_annotation():
    result = parse_ast("def process(value: int | str) -> None:\n    pass")

    assert isinstance(result.body[0], ast.FunctionDef)


def test_invalid_incomplete_assignment_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("x =")


def test_invalid_function_definition_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("def example(")


def test_invalid_unclosed_parenthesis_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("x = (1 + 2")


def test_invalid_unclosed_string_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast('message = "unterminated')


def test_invalid_indentation_raises_syntax_error():
    source = "def example():\nreturn 1"

    with pytest.raises(SyntaxError):
        parse_ast(source)


def test_invalid_unexpected_indent_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("    x = 1")


def test_invalid_multiple_statements_on_one_line_raises_syntax_error():
    with pytest.raises(SyntaxError):
        parse_ast("if True: x = 1; else: x = 2")


def test_invalid_none_input_raises_type_error():
    with pytest.raises((TypeError, SyntaxError)):
        parse_ast(None)


def test_invalid_integer_input_raises_type_error():
    with pytest.raises((TypeError, SyntaxError)):
        parse_ast(123)


def test_invalid_list_input_raises_type_error():
    with pytest.raises((TypeError, SyntaxError)):
        parse_ast(["x = 1"])


def test_invalid_bytes_input_raises_type_error():
    with pytest.raises((TypeError, SyntaxError)):
        parse_ast(b"x = 1")


def test_invalid_syntax_error_contains_message():
    with pytest.raises(SyntaxError) as exc_info:
        parse_ast("def = 123")

    assert str(exc_info.value)


def test_invalid_syntax_error_contains_line_information():
    with pytest.raises(SyntaxError) as exc_info:
        parse_ast("x = 1\ndef = 2")

    assert exc_info.value.lineno is not None
    assert exc_info.value.lineno >= 1


def test_parse_ast_returns_ast_instance():
    result = parse_ast("x = 1")

    assert isinstance(result, ast.AST)
