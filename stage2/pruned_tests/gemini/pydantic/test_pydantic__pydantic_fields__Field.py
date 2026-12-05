import pytest
from pydantic.fields import Field
from pydantic import BaseModel, ValidationError


def test_field_defaults_and_constraints():
    class Product(BaseModel):
        name: str = Field(min_length=2, max_length=20)
        price: float = Field(gt=0.0, default=1.0)
        tags: list[str] = Field(default_factory=list, alias="productTags")

    p = Product(name="pen", productTags=["stationery"])
    assert p.name == "pen"
    assert p.price == 1.0
    assert p.tags == ["stationery"]


def test_field_validation_errors():
    class M(BaseModel):
        x: int = Field(ge=10, le=20)

    with pytest.raises(ValidationError):
        M(x=5)
    with pytest.raises(ValidationError):
        M(x=25)
