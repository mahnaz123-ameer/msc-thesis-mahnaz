from typing_extensions import TypedDict
from pydantic import ConfigDict, TypeAdapter, ValidationError
from pydantic.config import with_config

def test_with_config_returns_same_class():
    class D(TypedDict): x:int
    assert with_config({"strict":True})(D) is D
def test_strict_typed_dict_rejects_string_integer():
    @with_config(ConfigDict(strict=True))
    class D(TypedDict): x:int
    try: TypeAdapter(D).validate_python({"x":"1"})
    except ValidationError: return
    assert False
def test_strict_typed_dict_accepts_integer():
    @with_config(ConfigDict(strict=True))
    class D(TypedDict): x:int
    assert TypeAdapter(D).validate_python({"x":2}) == {"x":2}
def test_extra_forbid_configuration():
    @with_config(extra="forbid")
    class D(TypedDict): x:int
    try: TypeAdapter(D).validate_python({"x":1,"y":2})
    except ValidationError: return
    assert False
def test_config_is_attached_to_class():
    @with_config(strict=True, title="Configured")
    class D(TypedDict): x:int
    assert D.__pydantic_config__["title"] == "Configured"
def test_empty_config_is_accepted():
    @with_config({})
    class D(TypedDict): x:int
    assert TypeAdapter(D).validate_python({"x":3})["x"] == 3
def test_config_preserves_class_name():
    @with_config(strict=False)
    class Record(TypedDict): x:int
    assert Record.__name__ == "Record"
def test_config_preserves_annotations():
    @with_config(strict=False)
    class D(TypedDict): x:int
    assert D.__annotations__["x"] is int
def test_multiple_config_options():
    @with_config(strict=True, extra="forbid")
    class D(TypedDict): x:int
    assert D.__pydantic_config__["strict"] is True
def test_configured_class_validates_normal_value():
    @with_config(strict=True)
    class D(TypedDict): x:int
    assert TypeAdapter(D).validate_python({"x":9}) == {"x":9}
