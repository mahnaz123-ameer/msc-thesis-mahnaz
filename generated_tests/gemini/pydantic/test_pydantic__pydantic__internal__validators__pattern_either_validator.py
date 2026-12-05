import re
import pytest
from pydantic._internal._validators import pattern_either_validator
from pydantic_core import PydanticCustomError


def test_pattern_either_validator_compiled_pattern():
    pat = re.compile(r"abc")
    assert pattern_either_validator(pat) is pat
    bpat = re.compile(b"abc")
    assert pattern_either_validator(bpat) is bpat


def test_pattern_either_validator_str_and_bytes():
    res_str = pattern_either_validator(r"\d+")
    assert isinstance(res_str, re.Pattern)
    assert res_str.pattern == r"\d+"

    res_bytes = pattern_either_validator(b"\d+")
    assert isinstance(res_bytes, re.Pattern)
    assert res_bytes.pattern == b"\d+"


def test_pattern_either_validator_invalid_regex_and_type():
    with pytest.raises(PydanticCustomError):
        pattern_either_validator(123)
    with pytest.raises(PydanticCustomError):
        pattern_either_validator("[unclosed")
