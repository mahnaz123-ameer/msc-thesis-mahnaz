import pytest

from blib2to3.pgen2.tokenize import tokenize


def test_tokenize_empty_source():
    assert list(tokenize("")) == []


def test_tokenize_simple_assignment():
    tokens = list(tokenize("x = 1"))

    assert [token[1] for token in tokens] == ["x", "=", "1", ""]


def test_tokenize_variable_declaration():
    tokens = list(tokenize("name = 'Alice'"))

    assert [token[1] for token in tokens] == [
        "name", "=", "'", "Alice", "'", ""
    ]


def test_tokenize_multiple_statements():
    tokens = list(tokenize("x = 1\ny = 2"))

    assert [token[1] for token in tokens] == [
        "x", "=", "1", "\n", "y", "=", "2", ""
    ]


def test_tokenize_source_with_trailing_newline():
    tokens = list(tokenize("x = 1\n"))

    assert [token[1] for token in tokens] == ["x", "=", "1", "\n", ""]


def test_tokenize_source_without_trailing_newline():
    tokens = list(tokenize("x = 1"))

    assert all(token[1] != "" for token in tokens)


def test_tokenize_python_keywords():
    tokens = list(tokenize("if True:\n    pass"))

    token_strings = [token[1] for token in tokens]

    assert "if" in token_strings
    assert "True" in token_strings
    assert ":" in token_strings
    assert "pass" in token_strings


def test_tokenize_async_keyword():
    tokens = list(tokenize("async def main():\n    pass"))

    async_tokens = [token for token in tokens if token[1] == "async"]

    assert len(async_tokens) == 1
    assert async_tokens[0][0].name == "ASYNC"


def test_tokenize_await_keyword():
    tokens = list(tokenize("await function()"))

    await_tokens = [token for token in tokens if token[1] == "await"]

    assert len(await_tokens) == 1
    assert await_tokens[0][0].name == "AWAIT"


def test_tokenize_async_and_await_together():
    tokens = list(tokenize("async def f():\n    await g()"))

    async_tokens = [token for token in tokens if token[1] == "async"]
    await_tokens = [token for token in tokens if token[1] == "await"]

    assert async_tokens[0][0].name == "ASYNC"
    assert await_tokens[0][0].name == "AWAIT"


def test_tokenize_ellipsis_as_three_dots():
    tokens = list(tokenize("..."))

    dot_tokens = [token for token in tokens if token[1] == "."]

    assert len(dot_tokens) == 3
    assert [token[2] for token in dot_tokens] == [
        (1, 0), (1, 1), (1, 2)
    ]
    assert [token[3] for token in dot_tokens] == [
        (1, 1), (1, 2), (1, 3)
    ]


def test_tokenize_ellipsis_inside_expression():
    tokens = list(tokenize("x = ..."))

    dot_tokens = [token for token in tokens if token[1] == "."]

    assert len(dot_tokens) == 3


def test_tokenize_multiple_ellipses():
    tokens = list(tokenize("... + ..."))

    dot_tokens = [token for token in tokens if token[1] == "."]

    assert len(dot_tokens) == 6


def test_tokenize_comments():
    tokens = list(tokenize("x = 1  # comment"))

    comment_tokens = [
        token for token in tokens if token[1].startswith("#")
    ]

    assert len(comment_tokens) == 1
    assert comment_tokens[0][1] == "# comment"


def test_tokenize_multiline_comments():
    source = "x = 1  # first\ny = 2  # second"
    tokens = list(tokenize(source))

    comments = [token[1] for token in tokens if token[1].startswith("#")]

    assert comments == ["# first", "# second"]


def test_tokenize_string_literals():
    tokens = list(tokenize('x = "hello"'))

    strings = [token[1] for token in tokens if token[1] == '"']

    assert len(strings) == 2


def test_tokenize_single_quoted_string():
    tokens = list(tokenize("x = 'hello'"))

    assert "'" in [token[1] for token in tokens]
    assert "hello" in [token[1] for token in tokens]


def test_tokenize_triple_quoted_string():
    tokens = list(tokenize('x = """hello world"""'))

    token_strings = [token[1] for token in tokens]

    assert '"""' in token_strings
    assert "hello world" in token_strings


def test_tokenize_multiline_string():
    source = 'x = """hello\nworld"""'
    tokens = list(tokenize(source))

    assert any("hello" in token[1] for token in tokens)
    assert any("world" in token[1] for token in tokens)


def test_tokenize_f_string():
    tokens = list(tokenize('name = f"Hello {user}"'))

    token_strings = [token[1] for token in tokens]

    assert "f" in token_strings or 'f"Hello {user}"' in token_strings
    assert "user" in token_strings


def test_tokenize_raw_string():
    tokens = list(tokenize(r'x = r"\n"'))

    token_strings = [token[1] for token in tokens]

    assert "r" in token_strings
    assert r"\n" in token_strings


def test_tokenize_import_statement():
    tokens = list(tokenize("import os"))

    assert [token[1] for token in tokens if token[1]] == ["import", "os"]


def test_tokenize_from_import_statement():
    tokens = list(tokenize("from os import path"))

    token_strings = [token[1] for token in tokens if token[1]]

    assert token_strings == ["from", "os", "import", "path"]


def test_tokenize_lazy_import_statement():
    tokens = list(tokenize("lazy import os"))

    token_strings = [token[1] for token in tokens]

    assert "lazy" in token_strings
    lazy_token = next(token for token in tokens if token[1] == "lazy")
    assert lazy_token[0].name == "LAZY"


def test_tokenize_lazy_as_identifier():
    tokens = list(tokenize("lazy = True"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")

    assert lazy_token[0].name == "NAME"


def test_tokenize_lazy_from_import():
    tokens = list(tokenize("lazy from os import path"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")

    assert lazy_token[0].name == "LAZY"


def test_tokenize_lazy_not_at_statement_start():
    tokens = list(tokenize("x = lazy"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")

    assert lazy_token[0].name == "NAME"


def test_tokenize_lazy_after_semicolon():
    tokens = list(tokenize("x = 1; lazy import os"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")

    assert lazy_token[0].name == "LAZY"


def test_tokenize_lazy_after_colon():
    tokens = list(tokenize("if True: lazy import os"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")

    assert lazy_token[0].name == "LAZY"


def test_tokenize_lazy_before_non_import_statement():
    tokens = list(tokenize("lazy x = 1"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")

    assert lazy_token[0].name == "NAME"


def test_tokenize_indentation():
    source = "if True:\n    x = 1"
    tokens = list(tokenize(source))

    token_names = [token[0].name for token in tokens]

    assert "INDENT" in token_names
    assert "DEDENT" in token_names


def test_tokenize_multiple_indentation_levels():
    source = "if True:\n    if False:\n        pass"
    tokens = list(tokenize(source))

    token_names = [token[0].name for token in tokens]

    assert token_names.count("INDENT") == 2
    assert token_names.count("DEDENT") == 2


def test_tokenize_parentheses():
    tokens = list(tokenize("x = (1 + 2)"))

    token_strings = [token[1] for token in tokens]

    assert "(" in token_strings
    assert ")" in token_strings


def test_tokenize_brackets_and_braces():
    tokens = list(tokenize("x = [1, 2, {'a': 3}]"))

    token_strings = [token[1] for token in tokens]

    assert "[" in token_strings
    assert "]" in token_strings
    assert "{" in token_strings
    assert "}" in token_strings


def test_tokenize_operators():
    tokens = list(tokenize("x = a + b * c - d / e"))

    token_strings = [token[1] for token in tokens]

    for operator in ["=", "+", "*", "-", "/"]:
        assert operator in token_strings


def test_tokenize_comparison_operators():
    tokens = list(tokenize("x == y and a != b"))

    token_strings = [token[1] for token in tokens]

    assert "==" in token_strings
    assert "!=" in token_strings
    assert "and" in token_strings


def test_tokenize_unicode_identifiers():
    tokens = list(tokenize("名前 = 'value'"))

    assert any(token[1] == "名前" for token in tokens)


def test_tokenize_unicode_string_content():
    tokens = list(tokenize("x = 'こんにちは'"))

    assert any(token[1] == "こんにちは" for token in tokens)


def test_tokenize_source_line_metadata():
    source = "x = 1\ny = 2"
    tokens = list(tokenize(source))

    x_token = next(token for token in tokens if token[1] == "x")
    y_token = next(token for token in tokens if token[1] == "y")

    assert x_token[4] == "x = 1"
    assert y_token[4] == "y = 2"


def test_tokenize_token_positions():
    tokens = list(tokenize("x = 123"))

    x_token = next(token for token in tokens if token[1] == "x")
    number_token = next(token for token in tokens if token[1] == "123")

    assert x_token[2] == (1, 0)
    assert x_token[3] == (1, 1)
    assert number_token[2] == (1, 4)
    assert number_token[3] == (1, 7)


def test_tokenize_empty_lines():
    tokens = list(tokenize("x = 1\n\n\ny = 2"))

    assert any(token[1] == "\n" for token in tokens)


def test_tokenize_whitespace_only_source():
    assert list(tokenize("   \n   ")) == []


def test_tokenize_tabs():
    tokens = list(tokenize("x\t=\t1"))

    token_strings = [token[1] for token in tokens]

    assert "x" in token_strings
    assert "=" in token_strings
    assert "1" in token_strings


def test_tokenize_semicolon_separated_statements():
    tokens = list(tokenize("x = 1; y = 2"))

    token_strings = [token[1] for token in tokens]

    assert ";" in token_strings
    assert token_strings.count("x") == 1
    assert token_strings.count("y") == 1


def test_tokenize_invalid_input_type_none():
    with pytest.raises(AttributeError):
        list(tokenize(None))


def test_tokenize_invalid_input_type_integer():
    with pytest.raises(AttributeError):
        list(tokenize(123))


def test_tokenize_invalid_input_type_list():
    with pytest.raises(AttributeError):
        list(tokenize(["x = 1"]))


def test_tokenize_unterminated_parenthesis():
    with pytest.raises(Exception):
        list(tokenize("x = (1 + 2"))


def test_tokenize_unterminated_bracket():
    with pytest.raises(Exception):
        list(tokenize("x = [1, 2"))


def test_tokenize_unterminated_brace():
    with pytest.raises(Exception):
        list(tokenize("x = {1: 2"))


def test_tokenize_unterminated_triple_quoted_string():
    with pytest.raises(Exception):
        list(tokenize('x = """hello'))


def test_tokenize_unterminated_single_quoted_string():
    with pytest.raises(Exception):
        list(tokenize("x = 'hello"))


def test_tokenize_invalid_indentation():
    source = "if True:\n    x = 1\n  y = 2"

    with pytest.raises(Exception):
        list(tokenize(source))


def test_tokenize_returns_iterator():
    result = tokenize("x = 1")

    assert iter(result) is result


def test_tokenize_can_be_consumed_incrementally():
    result = tokenize("x = 1")

    first = next(result)

    assert first[1] == "x"
    assert next(result)[1] == "="


def test_token_info_contains_five_fields():
    tokens = list(tokenize("x = 1"))

    for token in tokens:
        assert len(token) == 5


def test_tokenize_does_not_emit_whitespace_tokens():
    tokens = list(tokenize("x    =    1"))

    assert all(token[1] != "    " for token in tokens)


def test_tokenize_empty_comment():
    tokens = list(tokenize("#"))

    assert any(token[1] == "#" for token in tokens)


def test_tokenize_numeric_literals():
    tokens = list(tokenize("a = 123; b = 3.14; c = 0xFF"))

    token_strings = [token[1] for token in tokens]

    assert "123" in token_strings
    assert "3.14" in token_strings
    assert "0xFF" in token_strings


def test_tokenize_boolean_and_none_literals():
    tokens = list(tokenize("a = True; b = False; c = None"))

    token_strings = [token[1] for token in tokens]

    assert "True" in token_strings
    assert "False" in token_strings
    assert "None" in token_strings


def test_tokenize_multiple_lazy_imports():
    source = "lazy import os\nlazy from pathlib import Path"
    tokens = list(tokenize(source))

    lazy_tokens = [token for token in tokens if token[1] == "lazy"]

    assert len(lazy_tokens) == 2
    assert all(token[0].name == "LAZY" for token in lazy_tokens)


def test_tokenize_lazy_before_regular_import():
    tokens = list(tokenize("lazy import os"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")
    import_token = next(token for token in tokens if token[1] == "import")

    assert lazy_token[0].name == "LAZY"
    assert lazy_token[2] < import_token[2]


def test_tokenize_lazy_before_from_import():
    tokens = list(tokenize("lazy from os import path"))

    lazy_token = next(token for token in tokens if token[1] == "lazy")
    from_token = next(token for token in tokens if token[1] == "from")

    assert lazy_token[0].name == "LAZY"
    assert from_token[2] > lazy_token[2]
