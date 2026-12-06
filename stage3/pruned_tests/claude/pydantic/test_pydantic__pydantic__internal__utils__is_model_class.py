import dataclasses

import pytest
from pydantic import BaseModel

from pydantic._internal._utils import is_model_class


class User(BaseModel):
    name: str


class Admin(User):
    level: int = 1


def test_model_subclass_is_true():
    assert is_model_class(User) is True


def test_nested_subclass_is_true():
    assert is_model_class(Admin) is True


def test_base_model_itself_is_false():
    assert is_model_class(BaseModel) is False


def test_model_instance_is_false():
    assert is_model_class(User(name="a")) is False


def test_plain_class_is_false():
    class Plain:
        pass

    assert is_model_class(Plain) is False


def test_dataclass_is_false():
    @dataclasses.dataclass
    class DC:
        x: int

    assert is_model_class(DC) is False


def test_generic_alias_is_false():
    assert is_model_class(list[int]) is False


@pytest.mark.parametrize("value", [None, 1, "User", int, object])
def test_other_values_are_false(value):
    assert is_model_class(value) is False


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        is_model_class()
