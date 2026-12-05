from dataclasses import FrozenInstanceError
import pytest
from pydantic.dataclasses import dataclass, is_pydantic_dataclass
from pydantic import ConfigDict, ValidationError


def test_pydantic_dataclass_basic_and_validation():
    @dataclass
    class User:
        id: int
        name: str = "anon"

    assert is_pydantic_dataclass(User) is True
    u = User(id="42")
    assert u.id == 42
    assert u.name == "anon"

    with pytest.raises(ValidationError):
        User(id="not-an-int")


def test_pydantic_dataclass_with_config_and_frozen():
    @dataclass(frozen=True, config=ConfigDict(str_strip_whitespace=True))
    class Item:
        title: str

    it = Item(title="  book  ")
    assert it.title == "book"
    with pytest.raises(FrozenInstanceError):
        it.title = "other"
