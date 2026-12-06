import pytest
from pydantic.types import conbytes
from pydantic import BaseModel, ValidationError


def test_conbytes_valid_and_bounds():
    class M(BaseModel):
        data: conbytes(min_length=2, max_length=4, strict=True)

    m = M(data=b"abc")
    assert m.data == b"abc"
    assert M(data=b"ab").data == b"ab"
    assert M(data=b"abcd").data == b"abcd"


def test_conbytes_invalid_length_and_strict():
    class M(BaseModel):
        data: conbytes(min_length=2, max_length=3, strict=True)

    with pytest.raises(ValidationError):
        M(data=b"a")
    with pytest.raises(ValidationError):
        M(data=b"abcd")
    with pytest.raises(ValidationError):
        M(data="abc")
