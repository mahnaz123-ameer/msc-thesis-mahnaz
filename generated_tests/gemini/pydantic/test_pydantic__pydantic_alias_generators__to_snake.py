import pytest
from pydantic.alias_generators import to_snake


@pytest.mark.parametrize(
    "input_str,expected",
    [
        # camelCase and PascalCase
        ("camelCase", "camel_case"),
        ("PascalCase", "pascal_case"),
        ("HTTPServer", "http_server"),
        ("HTTPResponseCode", "http_response_code"),
        ("ABCHello", "abc_hello"),
        ("HelloABC", "hello_abc"),
        ("XMLHttpRequest", "xml_http_request"),
        # kebab-case
        ("kebab-case", "kebab_case"),
        ("foo-bar-baz", "foo_bar_baz"),
        ("Pascal-Case-Test", "pascal_case_test"),
        # snake_case (already snake_case)
        ("snake_case", "snake_case"),
        ("already_snake_case", "already_snake_case"),
        # numbers handling
        ("field1Name", "field_1_name"),
        ("fieldName2", "field_name_2"),
        ("123Number", "123_number"),
        ("abc123xyz", "abc_123_xyz"),
        ("JSON2File", "json_2_file"),
        # single letters and short strings
        ("A", "a"),
        ("a", "a"),
        ("AB", "ab"),
        ("aB", "a_b"),
        ("", ""),
        # mixed/edge cases
        ("foo_bar-bazQux", "foo_bar_baz_qux"),
        ("XMLParser2", "xml_parser_2"),
        ("2FAAuthentication", "2_fa_authentication"),
    ],
)
def test_to_snake_normal_cases(input_str, expected):
    assert to_snake(input_str) == expected


def test_to_snake_invalid_input_types():
    # Since type hints suggest str, let's verify behavior or raise behavior with non-string inputs if applicable,
    # or ensure TypeError is raised for invalid types where string methods are called.
    with pytest.raises(AttributeError):
        to_snake(None)  # type: ignore

    with pytest.raises(AttributeError):
        to_snake(123)  # type: ignore
