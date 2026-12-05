import pytest
from pydantic import BaseModel, ValidationError
from pydantic.functional_serializers import model_serializer


def test_model_serializer_normal():
    class Model(BaseModel):
        x: int
        y: int

        @model_serializer
        def serialize_model(self):
            return {"sum": self.x + self.y, "product": self.x * self.y}

    m = Model(x=3, y=4)
    assert m.model_dump() == {"sum": 7, "product": 12}
    assert m.model_dump_json() == '{"sum":7,"product":12}'


def test_model_serializer_mode_wrap():
    class Model(BaseModel):
        value: str

        @model_serializer(mode="wrap")
        def serialize_wrap(self, handler):
            res = handler(self)
            res["value"] = res["value"].upper()
            res["extra"] = "added"
            return res

    m = Model(value="hello")
    assert m.model_dump() == {"value": "HELLO", "extra": "added"}


def test_model_serializer_mode_plain():
    class Model(BaseModel):
        a: int

        @model_serializer(mode="plain")
        def serialize_plain(self):
            return f"value:{self.a}"

    m = Model(a=42)
    assert m.model_dump() == "value:42"


def test_model_serializer_return_non_dict_plain():
    class Model(BaseModel):
        val: int

        @model_serializer
        def serialize(self) -> int:
            return self.val * 2

    m = Model(val=10)
    assert m.model_dump() == 20


def test_model_serializer_with_when_used():
    class Model(BaseModel):
        data: str

        @model_serializer(when_used="json")
        def serialize_json_only(self):
            return {"data_upper": self.data.upper()}

    m = Model(data="test")
    # When used normally (dict), the serializer shouldn't trigger if when_used="json"
    assert m.model_dump() == {"data": "test"}
    # When serialized to json, it should use the custom serializer
    assert m.model_dump_json() == '{"data_upper":"TEST"}'


def test_model_serializer_invalid_arguments():
    # Invalid mode should raise configuration errors during class construction
    with pytest.raises((ValidationError, ValueError, TypeError)):
        class Model(BaseModel):
            x: int

            @model_serializer(mode="invalid_mode")
            def serialize_invalid(self):
                return self.x
