import pytest

from pydantic.networks import validate_email
from pydantic_core import PydanticCustomError

pytest.importorskip("email_validator")


def test_simple_email():
    assert validate_email("john@example.com") == ("john", "john@example.com")


def test_returns_tuple_of_two_strings():
    result = validate_email("a@example.com")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(x, str) for x in result)


def test_pretty_email_unquoted_name():
    assert validate_email("John Doe <john@example.com>") == ("John Doe", "john@example.com")


def test_pretty_email_quoted_name():
    assert validate_email('"John Doe" <john@example.com>') == ("John Doe", "john@example.com")


def test_whitespace_stripped():
    assert validate_email("  jane@example.com  ") == ("jane", "jane@example.com")


def test_domain_normalized_to_lowercase():
    name, email = validate_email("Foo@EXAMPLE.COM")
    assert email == "Foo@example.com"
    assert name == "Foo"


def test_plus_addressing():
    assert validate_email("a+tag@example.com") == ("a+tag", "a+tag@example.com")


def test_subdomain():
    assert validate_email("x@mail.example.co.uk")[1] == "x@mail.example.co.uk"


def test_missing_at_sign():
    with pytest.raises(PydanticCustomError):
        validate_email("not-an-email")


def test_empty_string():
    with pytest.raises(PydanticCustomError):
        validate_email("")


def test_missing_domain():
    with pytest.raises(PydanticCustomError):
        validate_email("user@")


def test_missing_local_part():
    with pytest.raises(PydanticCustomError):
        validate_email("@example.com")


def test_double_at():
    with pytest.raises(PydanticCustomError):
        validate_email("a@b@example.com")


def test_ip_literal_domain_rejected():
    with pytest.raises(PydanticCustomError):
        validate_email("user@[127.0.0.1]")


def test_too_long_email():
    long_value = "a" * 2050 + "@example.com"
    with pytest.raises(PydanticCustomError) as exc:
        validate_email(long_value)
    assert "Length must not exceed" in str(exc.value)


def test_carriage_return_rejected():
    with pytest.raises(PydanticCustomError) as exc:
        validate_email("john@example.com\r")
    assert "Carriage return" in str(exc.value)


def test_newline_rejected():
    with pytest.raises(PydanticCustomError):
        validate_email("john\n@example.com")


def test_error_type_is_value_error():
    with pytest.raises(PydanticCustomError) as exc:
        validate_email("bad")
    assert exc.value.type == "value_error"
    assert "value is not a valid email address" in str(exc.value)


def test_space_in_local_part_rejected():
    with pytest.raises(PydanticCustomError):
        validate_email("jo hn@example.com")
