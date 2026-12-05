from dataclasses import dataclass
from typing import TypedDict
import pytest
from pydantic.config import with_config
from pydantic import BaseModel, ConfigDict, PydanticUserError, TypeAdapter


def test_with_config_on_typed_dict():
    @with_config(ConfigDict(str_to_lower=True))
    class TD(TypedDict):
        name: str

    ta = TypeAdapter(TD)
    assert ta.validate_python({"name": "ALICE"}) == {"name": "alice"}


def test_with_config_kwargs():
    @with_config(str_strip_whitespace=True)
    @dataclass
    class DC:
        name: str

    ta = TypeAdapter(DC)
    assert ta.validate_python({"name": "  bob  "}).name == "bob"


def test_with_config_both_config_and_kwargs_raises():
    with pytest.raises(ValueError, match="Cannot specify both"):
        with_config(ConfigDict(str_to_lower=True), str_strip_whitespace=True)


def test_with_config_on_basemodel_raises():
    with pytest.raises(PydanticUserError) as exc_info:
        @with_config(str_to_lower=True)
        class M(BaseModel):
            x: str
    assert exc_info.value.code == "with-config-on-model"
