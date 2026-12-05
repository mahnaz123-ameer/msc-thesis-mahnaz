import pytest
from pydantic import BaseModel, ValidationError
from pydantic.functional_validators import model_validator

def make_model():
    class M(BaseModel):
        first:int
        second:int
        @model_validator(mode="after")
        def check_order(self):
            if self.first > self.second: raise ValueError("first must not exceed second")
            return self
    return M
def test_after_validator_accepts_equal_values():
    assert make_model()(first=1,second=1).second == 1
def test_after_validator_accepts_ascending_values():
    assert make_model()(first=1,second=2).first == 1
def test_after_validator_rejects_descending_values():
    with pytest.raises(ValidationError): make_model()(first=2,second=1)
def test_after_validator_runs_after_coercion():
    assert make_model()(first="1",second="3").second == 3
def test_after_validator_rejects_invalid_field():
    with pytest.raises(ValidationError): make_model()(first="bad",second=2)
def test_validator_accepts_zero():
    assert make_model()(first=0,second=0).first == 0
def test_validator_accepts_negative_order():
    assert make_model()(first=-2,second=-1).second == -1
def test_validator_rejects_negative_reverse_order():
    with pytest.raises(ValidationError): make_model()(first=-1,second=-2)
def test_validator_accepts_large_values():
    assert make_model()(first=10**6,second=10**6+1).second == 1000001
def test_validator_returns_model_instance():
    M=make_model(); assert isinstance(M(first=1,second=2),M)
