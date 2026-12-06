import pytest
from pydantic import BaseModel, ValidationError
from pydantic.fields import Field
def make_model(**kwargs):
    class M(BaseModel): x:int=Field(**kwargs)
    return M
def test_field_default_value():
    class M(BaseModel): x:int=Field(default=3)
    assert M().x==3
def test_field_required_without_default():
    class M(BaseModel): x:int=Field(gt=0)
    with pytest.raises(ValidationError): M()
def test_field_gt_accepts_above_bound():
    assert make_model(gt=0)(x=1).x==1
def test_field_gt_rejects_boundary():
    with pytest.raises(ValidationError): make_model(gt=0)(x=0)
def test_field_ge_accepts_boundary():
    assert make_model(ge=2)(x=2).x==2
def test_field_lt_rejects_boundary():
    with pytest.raises(ValidationError): make_model(lt=5)(x=5)
def test_field_le_accepts_boundary():
    assert make_model(le=5)(x=5).x==5
def test_field_alias():
    class M(BaseModel): x:int=Field(alias="value")
    assert M.model_validate({"value":4}).x==4
def test_field_description_metadata():
    class M(BaseModel): x:int=Field(description="count")
    assert M.model_fields["x"].description=="count"
def test_field_default_factory():
    class M(BaseModel): x:list[int]=Field(default_factory=list)
    assert M().x==[]
