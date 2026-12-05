import pytest
from pydantic.main import create_model
from pydantic import BaseModel, ConfigDict, Field, ValidationError


def test_create_model_basic_and_defaults():
    User = create_model(
        "User",
        id=(int, ...),
        name=(str, "guest"),
        score=(int, Field(default=0, ge=0)),
    )
    assert issubclass(User, BaseModel)
    u = User(id="10")
    assert u.id == 10
    assert u.name == "guest"
    assert u.score == 0

    with pytest.raises(ValidationError):
        User(id=1, score=-5)


def test_create_model_with_config_and_base():
    class Base(BaseModel):
        base_field: str = "ok"

    Sub = create_model(
        "Sub",
        __base__=Base,
        __config__=ConfigDict(extra="forbid"),
        x=int,
    )
    s = Sub(x=1)
    assert s.base_field == "ok"
    assert s.x == 1
    with pytest.raises(ValidationError):
        Sub(x=1, unknown=2)
