import pytest
from pydantic import BaseModel, ValidationError
from pydantic.main import create_model
def test_create_empty_model():
    M=create_model("M"); assert isinstance(M(),BaseModel)
def test_create_model_with_required_field():
    M=create_model("M",x=(int,...)); assert M(x=2).x==2
def test_create_model_coerces_field():
    M=create_model("M",x=(int,...)); assert M(x="3").x==3
def test_create_model_rejects_missing_required():
    M=create_model("M",x=(int,...))
    with pytest.raises(ValidationError): M()
def test_create_model_default():
    M=create_model("M",x=(int,4)); assert M().x==4
def test_create_model_multiple_fields():
    M=create_model("M",x=(int,...),y=(str,"a")); assert M(x=1).y=="a"
def test_create_model_custom_config():
    M=create_model("M",__config__={"extra":"forbid"},x=(int,...))
    with pytest.raises(ValidationError): M(x=1,z=2)
def test_create_model_preserves_name():
    M=create_model("NamedModel",x=(int,...)); assert M.__name__=="NamedModel"
def test_create_model_schema_has_properties():
    M=create_model("M",x=(int,...)); assert "x" in M.model_json_schema()["properties"]
def test_create_model_instance_dump():
    M=create_model("M",x=(int,...)); assert M(x=5).model_dump()=={"x":5}
