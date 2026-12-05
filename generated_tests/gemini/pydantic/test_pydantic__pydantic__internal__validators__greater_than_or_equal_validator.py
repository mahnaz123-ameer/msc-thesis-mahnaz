import pytest
from pydantic._internal._validators import greater_than_or_equal_validator
from pydantic_core import PydanticKnownError


def test_greater_than_or_equal_validator_valid():
    assert greater_than_or_equal_validator(5, 5) == 5
    assert greater_than_or_equal_validator(10, 5) == 10
    assert greater_than_or_equal_validator(1.5, 1.5) == 1.5


def test_greater_than_or_equal_validator_too_small():
    with pytest.raises(PydanticKnownError):
        greater_than_or_equal_validator(4, 5)


def test_greater_than_or_equal_validator_incomparable_types():
    with pytest.raises(TypeError, match="Unable to apply constraint 'ge'"):
        greater_than_or_equal_validator("abc", 5)
