import pytest
from pydantic.alias_generators import to_snake


@pytest.mark.parametrize(
    "input_str,expected",
    [
        # camelCase and PascalCase
        
        
        
        ("HTTPResponseCode", "http_response_code"),
        
        
        
        # kebab-case
        
        
        
        # snake_case (already snake_case)
        
        
        # numbers handling
        ("field1Name", "field_1_name"),
        
        
        ("abc123xyz", "abc_123_xyz"),
        ("JSON2File", "json_2_file"),
        # single letters and short strings
        
        
        
        
        
        # mixed/edge cases
        ("foo_bar-bazQux", "foo_bar_baz_qux"),
        
        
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
