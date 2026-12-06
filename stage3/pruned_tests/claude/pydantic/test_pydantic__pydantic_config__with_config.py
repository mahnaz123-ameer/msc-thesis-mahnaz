import dataclasses
from typing import TypedDict

import pytest

from pydantic.config import with_config


def test_returns_decorator():
    decorator = with_config({'str_to_lower': True})
    assert callable(decorator)


def test_sets_pydantic_config_on_typeddict():
    @with_config({'str_to_lower': True})
    class Model(TypedDict):
        x: str

    assert Model.__pydantic_config__ == {'str_to_lower': True}


def test_returns_same_class():
    class Model(TypedDict):
        x: int

    result = with_config({'extra': 'forbid'})(Model)
    assert result is Model


def test_on_plain_class():
    @with_config({'frozen': True})
    class Plain:
        pass

    assert Plain.__pydantic_config__ == {'frozen': True}


def test_on_stdlib_dataclass():
    @with_config({'validate_assignment': True})
    @dataclasses.dataclass
    class DC:
        a: int

    assert DC.__pydantic_config__['validate_assignment'] is True
    assert DC(a=1).a == 1


def test_empty_config():
    @with_config({})
    class Empty(TypedDict):
        pass

    assert Empty.__pydantic_config__ == {}


def test_keyword_arguments_form():
    @with_config(str_to_lower=True)
    class Model(TypedDict):
        x: str

    assert Model.__pydantic_config__ == {'str_to_lower': True}


def test_config_applied_in_type_adapter():
    from pydantic import TypeAdapter

    @with_config({'str_to_lower': True})
    class Model(TypedDict):
        x: str

    ta = TypeAdapter(Model)
    assert ta.validate_python({'x': 'ABC'}) == {'x': 'abc'}


def test_extra_forbid_enforced():
    from pydantic import TypeAdapter, ValidationError

    @with_config({'extra': 'forbid'})
    class Model(TypedDict):
        x: int

    ta = TypeAdapter(Model)
    with pytest.raises(ValidationError):
        ta.validate_python({'x': 1, 'y': 2})


def test_different_classes_get_independent_config():
    @with_config({'frozen': True})
    class A:
        pass

    @with_config({'frozen': False})
    class B:
        pass

    assert A.__pydantic_config__ == {'frozen': True}
    assert B.__pydantic_config__ == {'frozen': False}


def test_positional_and_keyword_together_raises():
    with pytest.raises(ValueError):
        with_config({'frozen': True}, str_to_lower=True)
