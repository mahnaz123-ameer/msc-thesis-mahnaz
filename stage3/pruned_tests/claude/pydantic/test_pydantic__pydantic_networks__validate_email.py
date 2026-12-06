import pytest

from pydantic.networks import validate_email
from pydantic_core import PydanticCustomError

pytest.importorskip("email_validator")




def test_returns_tuple_of_two_strings():
    result = validate_email("a@example.com")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(x, str) for x in result)


def test_pretty_email_unquoted_name():
    assert validate_email("John Doe <john@example.com>") == ("John Doe", "john@example.com")






def test_domain_normalized_to_lowercase():
    name, email = validate_email("Foo@EXAMPLE.COM")
    assert email == "Foo@example.com"
    assert name == "Foo"




def test_subdomain():
    assert validate_email("x@mail.example.co.uk")[1] == "x@mail.example.co.uk"


def test_missing_at_sign():
    with pytest.raises(PydanticCustomError):
        validate_email("not-an-email")












def test_too_long_email():
    long_value = "a" * 2050 + "@example.com"
    with pytest.raises(PydanticCustomError) as exc:
        validate_email(long_value)
    assert "Length must not exceed" in str(exc.value)


def test_carriage_return_rejected():
    with pytest.raises(PydanticCustomError) as exc:
        validate_email("john@example.com\r")
    assert "Carriage return" in str(exc.value)




def test_error_type_is_value_error():
    with pytest.raises(PydanticCustomError) as exc:
        validate_email("bad")
    assert exc.value.type == "value_error"
    assert "value is not a valid email address" in str(exc.value)


