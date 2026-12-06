import pytest
from pydantic._internal._validators import less_than_or_equal_validator
from pydantic_core import PydanticKnownError


def test_less_than_or_equal_validator_valid():
    assert less_than_or_equal_validator(5, 5) == 5
    assert less_than_or_equal_validator(3, 5) == 3
    assert less_than_or_equal_validator(-1.0, 0.0) == -1.0


def test_less_than_or_equal_validator_too_large():
    with pytest.raises(PydanticKnownError):
        less_than_or_equal_validator(6, 5)


def test_less_than_or_equal_validator_incomparable_types():
    with pytest.raises(TypeError, match="Unable to apply constraint 'le'"):
        less_than_or_equal_validator("abc", 5)
