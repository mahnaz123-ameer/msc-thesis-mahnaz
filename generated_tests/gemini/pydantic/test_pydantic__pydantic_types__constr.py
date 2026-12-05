import re
import pytest
from pydantic import BaseModel, ValidationError
from pydantic.types import constr


def test_constr_basic():
    String쏟 = constr(min_length=2, max_length=5)

    class Model(BaseModel):
        val: String쏟

    assert Model(val='abc').val == 'abc'

    with pytest.raises(ValidationError):
        Model(val='a')

    with pytest.raises(ValidationError):
        Model(val='abcdef')


def test_constr_strip_whitespace():
    class Model(BaseModel):
        val: constr(strip_whitespace=True)

    m = Model(val='  hello  ')
    assert m.val == 'hello'


def test_constr_to_upper_and_lower():
    class UpperModel(BaseModel):
        val: constr(to_upper=True)

    assert UpperModel(val='hello').val == 'HELLO'

    class LowerModel(BaseModel):
        val: constr(to_lower=True)

    assert LowerModel(val='WORLD').val == 'world'


def test_constr_pattern():
    class Model(BaseModel):
        val: constr(pattern=r'^A.*Z$')

    assert Model(val='ABCZ').val == 'ABCZ'

    with pytest.raises(ValidationError):
        Model(val='ABC')

    # Test with compiled pattern
    compiled_pattern = re.compile(r'^\d+$')

    class CompiledModel(BaseModel):
        val: constr(pattern=compiled_pattern)

    assert CompiledModel(val='12345').val == '12345'

    with pytest.raises(ValidationError):
        CompiledModel(val='12345a')


def test_constr_ascii_only():
    class Model(BaseModel):
        val: constr(ascii_only=True)

    assert Model(val='hello').val == 'hello'

    with pytest.raises(ValidationError):
        Model(val='héllö')


def test_constr_strict_mode():
    class Model(BaseModel):
        val: constr(strict=True)

    assert Model(val='hello').val == 'hello'

    # In strict mode, non-string types (like int) should not coerce to string
    with pytest.raises(ValidationError):
        Model(val=123)  # type: ignore[arg-type]


def test_constr_invalid_inputs():
    class Model(BaseModel):
        val: constr(min_length=3)

    # Not a string at all
    with pytest.raises(ValidationError):
        Model(val=None)  # type: ignore[arg-type]
