import pytest
from pydantic._internal._utils import is_valid_identifier


@pytest.mark.parametrize(
    "identifier",
    [
        "a",
        "z",
        "A",
        "Z",
        "_abc",
        "abc_",
        "abc123",
        "variable_name",
        "ValidIdentifier",
        "_1234",
        "__init__",
        "a_b_c_1_2_3",
    ],
)
def test_is_valid_identifier_normal_cases(identifier: str) -> None:
    assert is_valid_identifier(identifier) is True


@pytest.mark.parametrize(
    "keyword",
    [
        "def",
        "class",
        "return",
        "if",
        "else",
        "while",
        "for",
        "import",
        "from",
        "None",
        "True",
        "False",
        "and",
        "or",
        "not",
        "in",
        "is",
        "lambda",
        "pass",
        "raise",
    ],
)
def test_is_valid_identifier_keywords(keyword: str) -> None:
    assert is_valid_identifier(keyword) is False


@pytest.mark.parametrize(
    "invalid_identifier",
    [
        "",
        "123abc",
        "123",
        "abc-def",
        "abc.def",
        "abc def",
        "abc@def",
        "a+b",
        "a-b",
        "a.b",
        "class",  # keyword case just to be sure
        "not_a_valid_identifier!",
    ],
)
def test_is_valid_identifier_invalid_inputs(invalid_identifier: str) -> None:
    assert is_valid_identifier(invalid_identifier) is False
