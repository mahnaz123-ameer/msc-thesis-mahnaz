import pytest
from attr._next_gen import field
from attrs import define, Factory


def test_field_creation_defaults():
    """Test creating a field with default parameters."""
    f = field()
    @define
    class Dummy:
        x = f

    d = Dummy(x=42)
    assert d.x == 42


def test_field_with_default_value():
    """Test creating a field with a static default value."""
    @define
    class Dummy:
        x = field(default=100)

    d = Dummy()
    assert d.x == 100

    d2 = Dummy(x=50)
    assert d2.x == 50


def test_field_with_factory():
    """Test creating a field using a factory function."""
    @define
    class Dummy:
        items = field(factory=list)

    d1 = Dummy()
    d2 = Dummy()

    assert d1.items == []
    assert d1.items is not d2.items


def test_field_with_default_factory_object():
    """Test creating a field using Factory as default."""
    @define
    class Dummy:
        items = field(default=Factory(list))

    d = Dummy()
    assert d.items == []


def test_field_with_converter():
    """Test creating a field with a converter function."""
    @define
    class Dummy:
        x = field(converter=int)

    d = Dummy(x="123")
    assert d.x == 123
    assert isinstance(d.x, int)


def test_field_with_validator():
    """Test creating a field with a validator."""
    def positive_validator(inst, attr, value):
        if value <= 0:
            raise ValueError("Must be positive")

    @define
    class Dummy:
        x = field(validator=positive_validator)

    d = Dummy(x=5)
    assert d.x == 5

    with pytest.raises(ValueError, match="Must be positive"):
        Dummy(x=-1)


def test_field_with_multiple_validators():
    """Test creating a field with a list of validators."""
    def v1(inst, attr, value):
        if value < 0:
            raise ValueError("v1")

    def v2(inst, attr, value):
        if value > 10:
            raise ValueError("v2")

    @define
    class Dummy:
        x = field(validator=[v1, v2])

    assert Dummy(x=5).x == 5

    with pytest.raises(ValueError, match="v1"):
        Dummy(x=-1)

    with pytest.raises(ValueError, match="v2"):
        Dummy(x=15)


def test_field_repr_option():
    """Test repr option in field."""
    @define
    class Dummy:
        visible = field(repr=True)
        hidden = field(repr=False)
        custom = field(repr=lambda v: f"VAL:{v}")

    d = Dummy(visible=1, hidden=2, custom=3)
    r = repr(d)
    assert "visible=1" in r
    assert "hidden" not in r
    assert "custom='VAL:3'" in r or "custom=VAL:3" in r or "VAL:3" in r


def test_field_eq_and_order_options():
    """Test eq and order options."""
    @define(order=True)
    class Dummy:
        eq_field = field(eq=True)
        no_eq_field = field(eq=False)
        custom_eq = field(eq=lambda v: v.lower())

    d1 = Dummy(eq_field="A", no_eq_field=1, custom_eq="Hello")
    d2 = Dummy(eq_field="A", no_eq_field=99, custom_eq="HELLO")
    d3 = Dummy(eq_field="B", no_eq_field=1, custom_eq="Hello")

    assert d1 == d2
    assert d1 != d3
    assert d1 < d3


def test_field_hash_option():
    """Test hash configuration."""
    @define(frozen=True)
    class Dummy:
        x = field(hash=True)
        y = field(hash=False)

    d = Dummy(x=1, y=2)
    assert isinstance(hash(d), int)


def test_field_init_false():
    """Test field with init=False and a default value."""
    @define
    class Dummy:
        x = field(init=False, default=42)

    d = Dummy()
    assert d.x == 42

    with pytest.raises(TypeError):
        Dummy(x=10)


def test_field_kw_only():
    """Test keyword-only fields."""
    @define
    class Dummy:
        a = field()
        b = field(kw_only=True)

    d = Dummy(1, b=2)
    assert d.a == 1
    assert d.b == 2

    with pytest.raises(TypeError):
        Dummy(1, 2)


def test_field_alias():
    """Test field alias in init."""
    @define
    class Dummy:
        _private = field(alias="public_name")

    d = Dummy(public_name=123)
    assert d._private == 123


def test_field_metadata_and_type():
    """Test metadata and type parameters."""
    @define
    class Dummy:
        x = field(type=int, metadata={"unit": "kg"})

    attr = Dummy.__attrs_attrs__[0]
    assert attr.type is int
    assert attr.metadata["unit"] == "kg"
