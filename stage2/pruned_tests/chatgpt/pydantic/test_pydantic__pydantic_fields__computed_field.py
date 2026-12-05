from pydantic import BaseModel
from pydantic.fields import computed_field
def make_model():
    class M(BaseModel):
        x:int
        @computed_field
        @property
        def doubled(self)->int: return self.x*2
    return M
def test_computed_field_value():
    assert make_model()(x=3).doubled==6
def test_computed_field_in_dump():
    assert make_model()(x=4).model_dump()["doubled"]==8
def test_computed_field_does_not_change_input_fields():
    assert set(make_model().model_fields)=={"x"}
def test_computed_field_json_dump():
    assert '"doubled":10' in make_model()(x=5).model_dump_json()
def test_computed_field_zero():
    assert make_model()(x=0).doubled==0
def test_computed_field_negative():
    assert make_model()(x=-2).doubled==-4
def test_computed_field_updates_with_instance():
    m=make_model()(x=2); m.x=7; assert m.doubled==14
def test_computed_field_repr_enabled():
    class M(BaseModel):
        x:int
        @computed_field(repr=True)
        @property
        def twice(self)->int: return self.x*2
    assert "twice=6" in repr(M(x=3))
def test_computed_field_alias():
    class M(BaseModel):
        x:int
        @computed_field(alias="double")
        @property
        def twice(self)->int: return self.x*2
    assert M(x=3).model_dump(by_alias=True)["double"]==6
def test_computed_field_schema():
    assert "doubled" in make_model().model_json_schema(mode="serialization")["properties"]
