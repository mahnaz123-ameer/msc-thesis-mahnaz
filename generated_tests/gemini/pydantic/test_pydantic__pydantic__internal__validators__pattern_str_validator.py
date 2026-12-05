import re
import pytest
from pydantic._internal._validators import pattern_str_validator
from pydantic_core import PydanticCustomError


def test_pattern_str_validator_valid():
    pat = re.compile(r"abc")
    assert pattern_str_validator(pat) is pat
    compiled = pattern_str_validator(r"[a-z]+")
    assert isinstance(compiled, re.Pattern)
    assert compiled.pattern == r"[a-z]+"


def test_pattern_str_validator_rejects_bytes_and_bytes_pattern():
    with pytest.raises(PydanticCustomError):
        pattern_str_validator(b"abc")
    with pytest.raises(PydanticCustomError):
        pattern_str_validator(re.compile(b"abc"))


def test_pattern_str_validator_invalid_type_and_regex():
    with pytest.raises(PydanticCustomError):
        pattern_str_validator(123)
    with pytest.raises(PydanticCustomError):
        pattern_str_validator("[unclosed")
