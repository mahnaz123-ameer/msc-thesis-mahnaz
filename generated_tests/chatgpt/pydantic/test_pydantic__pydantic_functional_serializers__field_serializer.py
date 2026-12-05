from pydantic import BaseModel
from pydantic.functional_serializers import field_serializer

def make_model(mode="plain"):
    if mode == "wrap":
        class M(BaseModel):
            value:str
            @field_serializer("value", mode="wrap")
            def serialize_value(self, value, handler):
                return handler(value).upper()
    else:
        class M(BaseModel):
            value:str
            @field_serializer("value", mode="plain")
            def serialize_value(self, value):
                return value.upper()
    return M
def test_plain_serializer_changes_output():
    assert make_model()(value="a").model_dump()["value"] == "A"
def test_plain_serializer_handles_mixed_case():
    assert make_model()(value="AbC").model_dump()["value"] == "ABC"
def test_plain_serializer_string_json():
    assert make_model()(value="hi").model_dump_json() == '{"value":"HI"}'
def test_plain_serializer_does_not_change_model_value():
    m=make_model()(value="low"); m.model_dump(); assert m.value == "low"
def test_serializer_with_json_mode():
    assert make_model()(value="json").model_dump(mode="json")["value"] == "JSON"
def test_wrap_serializer_uses_handler():
    assert make_model("wrap")(value="abc").model_dump()["value"] == "ABC"
def test_wrap_serializer_json_dump():
    assert make_model("wrap")(value="xyz").model_dump_json() == '{"value":"XYZ"}'
def test_serializer_for_empty_text():
    assert make_model()(value="").model_dump()["value"] == ""
def test_serializer_for_unicode():
    assert make_model()(value="é").model_dump()["value"] == "É"
def test_serializer_field_remains_validated():
    import pytest
    from pydantic import ValidationError
    with pytest.raises(ValidationError): make_model()(value=2)
