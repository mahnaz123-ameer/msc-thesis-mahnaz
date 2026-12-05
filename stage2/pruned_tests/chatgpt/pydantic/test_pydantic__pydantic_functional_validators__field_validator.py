import pytest
from pydantic import BaseModel, ValidationError
from pydantic.functional_validators import field_validator
def make_model():
    class M(BaseModel):
        value:int
        @field_validator("value",mode="before")
        @classmethod
        def strip_and_parse(cls,v): return int(v.strip()) if isinstance(v,str) else v
    return M
def test_validator_parses_string_integer():
    assert make_model()(value=" 4 ").value==4
def test_validator_preserves_integer():
    assert make_model()(value=5).value==5
def test_validator_parses_zero():
    assert make_model()(value="0").value==0
def test_validator_parses_negative():
    assert make_model()(value="-2").value==-2
def test_validator_rejects_non_numeric():
    with pytest.raises(ValidationError): make_model()(value="bad")
def test_validator_rejects_blank():
    with pytest.raises(ValidationError): make_model()(value=" ")
def test_validator_works_in_validate_python():
    assert make_model().model_validate({"value":"8"}).value==8
def test_validator_errors_on_none():
    with pytest.raises(ValidationError): make_model()(value=None)
def test_validator_is_applied_each_instance():
    M=make_model(); assert [M(value=x).value for x in ("1","2")] == [1,2]
def test_validator_output_is_typed():
    assert isinstance(make_model()(value="3").value,int)
