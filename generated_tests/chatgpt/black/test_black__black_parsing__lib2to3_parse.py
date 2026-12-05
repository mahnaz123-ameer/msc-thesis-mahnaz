import pytest

from black.parsing import lib2to3_parse


def test_parse_simple_assignment():
    result = lib2to3_parse("x = 1")

    assert result is not None
    assert result.type is not None


def test_parse_simple_function_definition():
    result = lib2to3_parse("def greet():\n    return 'hello'")

    assert result is not None


def test_parse_class_definition():
    result = lib2to3_parse("class Example:\n    pass")

    assert result is not None


def test_parse_import_statement():
    result = lib2to3_parse("import os\nfrom sys import argv")

    assert result is not None


def test_parse_multiple_statements():
    result = lib2to3_parse("x = 10\ny = 20\nz = x + y")

    assert result is not None


def test_parse_empty_source():
    result = lib2to3_parse("")

    assert result is not None


def test_parse_whitespace_only_source():
    result = lib2to3_parse("   \n   ")

    assert result is not None


def test_parse_source_with_comments():
    result = lib2to3_parse("# This is a comment\nx = 1")

    assert result is not None


def test_parse_source_without_trailing_newline():
    result = lib2to3_parse("x = 1")

    assert result is not None


def test_parse_source_with_trailing_newline():
    result = lib2to3_parse("x = 1\n")

    assert result is not None


def test_parse_multiline_string():
    source = 'message = """hello\nworld"""'

    result = lib2to3_parse(source)

    assert result is not None


def test_parse_list_comprehension():
    result = lib2to3_parse("squares = [x * x for x in range(5)]")

    assert result is not None


def test_parse_async_function():
    result = lib2to3_parse("async def fetch():\n    await operation()")

    assert result is not None


def test_parse_match_statement():
    source = "match value:\n    case 1:\n        result = 'one'"

    result = lib2to3_parse(source)

    assert result is not None


def test_parse_with_target_versions():
    from black.mode import TargetVersion

    result = lib2to3_parse("x = 1", {TargetVersion.PY310})

    assert result is not None


def test_parse_with_multiple_target_versions():
    from black.mode import TargetVersion

    result = lib2to3_parse(
        "x = 1",
        {TargetVersion.PY37, TargetVersion.PY310},
    )

    assert result is not None


def test_parse_with_empty_target_versions():
    result = lib2to3_parse("x = 1", set())

    assert result is not None


def test_parse_invalid_syntax_raises_invalid_input():
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput):
        lib2to3_parse("def = 123")


def test_parse_unclosed_parenthesis_raises_invalid_input():
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput):
        lib2to3_parse("x = (1 + 2")


def test_parse_unclosed_string_raises_invalid_input():
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput):
        lib2to3_parse('message = "unterminated')


def test_parse_invalid_indentation_raises_invalid_input():
    from black.parsing import InvalidInput

    source = "def example():\nreturn 1"

    with pytest.raises(InvalidInput):
        lib2to3_parse(source)


def test_parse_invalid_token_raises_invalid_input():
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput):
        lib2to3_parse("x = @@")


def test_error_contains_line_and_column_information():
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput) as exc_info:
        lib2to3_parse("x = 1\ndef = 2")

    assert exc_info.value.lineno >= 1
    assert exc_info.value.column >= 1


def test_error_message_contains_faulty_line():
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput) as exc_info:
        lib2to3_parse("x = 1\ndef = 2")

    assert "def = 2" in str(exc_info.value)


def test_error_message_contains_parse_context():
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput) as exc_info:
        lib2to3_parse("def = 123")

    assert "cannot parse" in str(exc_info.value)


def test_error_message_includes_target_version():
    from black.mode import TargetVersion
    from black.parsing import InvalidInput

    with pytest.raises(InvalidInput) as exc_info:
        lib2to3_parse("def = 123", {TargetVersion.PY310})

    assert "target version" in str(exc_info.value)


def test_invalid_none_source_raises_attribute_error():
    with pytest.raises(AttributeError):
        lib2to3_parse(None)


def test_invalid_integer_source_raises_attribute_error():
    with pytest.raises(AttributeError):
        lib2to3_parse(123)


def test_invalid_target_versions_type_raises_error():
    with pytest.raises((TypeError, AttributeError)):
        lib2to3_parse("x = 1", None)


def test_invalid_target_version_value_raises_error():
    with pytest.raises((KeyError, TypeError, AttributeError)):
        lib2to3_parse("x = 1", {"INVALID_VERSION"})
