import pytest

from attr._make import attrib, Factory, NOTHING, _CountingAttr


def test_attrib_default_configuration():
    field = attrib()

    assert isinstance(field, _CountingAttr)
    assert field.default is NOTHING
    assert field.validator is None
    assert field.repr is True
    assert field.hash is None
    assert field.init is True
    assert field.metadata == {}
    assert field.type is None
    assert field.converter is None
    assert field.kw_only is None
    assert field.eq is True
    assert field.order is True
    assert field.on_setattr is None
    assert field.alias is None


def test_attrib_normal_arguments_and_metadata():
    def custom_validator(inst, attr, val):
        pass

    def custom_converter(val):
        return int(val)

    def custom_setter(inst, attr, val):
        return val

    field = attrib(
        default=10,
        validator=custom_validator,
        repr=False,
        hash=False,
        init=False,
        metadata={"unit": "kg"},
        type=int,
        converter=custom_converter,
        kw_only=True,
        eq=False,
        order=False,
        on_setattr=custom_setter,
        alias="weight_alias",
    )

    assert field.default == 10
    assert field.validator is custom_validator
    assert field.repr is False
    assert field.hash is False
    assert field.init is False
    assert field.metadata == {"unit": "kg"}
    assert field.type is int
    assert field.converter is custom_converter
    assert field.kw_only is True
    assert field.eq is False
    assert field.order is False
    assert field.on_setattr is custom_setter
    assert field.alias == "weight_alias"


def test_attrib_factory_wraps_default_as_factory():
    field = attrib(factory=list)

    assert isinstance(field.default, Factory)
    assert field.default.factory is list
    assert field.default.takes_self is False


def test_attrib_syntactic_sugar_lists_and_tuples():
    v1 = lambda inst, attr, val: None
    v2 = lambda inst, attr, val: None
    c1 = lambda val: str(val).strip()
    c2 = lambda val: val.lower()
    s1 = lambda inst, attr, val: val
    s2 = lambda inst, attr, val: val

    field = attrib(
        validator=[v1, v2],
        converter=(c1, c2),
        on_setattr=[s1, s2],
    )

    assert field.validator is not None
    assert field.validator is not v1
    assert field.converter is not None
    assert field.converter is not c1
    assert field.on_setattr is not None
    assert field.on_setattr is not s1


def test_attrib_boundary_hash_and_empty_collections():
    assert attrib(hash=True).hash is True
    assert attrib(hash=False).hash is False
    assert attrib(hash=None).hash is None

    empty_val_field = attrib(validator=[], converter=(), on_setattr=[])
    assert empty_val_field.validator == []
    assert empty_val_field.converter == ()
    assert empty_val_field.on_setattr is None


def test_attrib_invalid_hash_raises_type_error():
    with pytest.raises(TypeError, match="Invalid value for hash"):
        attrib(hash="invalid")  # type: ignore[arg-type]

    with pytest.raises(TypeError, match="Invalid value for hash"):
        attrib(hash=1)  # type: ignore[arg-type]


def test_attrib_factory_conflicts_and_non_callable_raise_value_error():
    with pytest.raises(ValueError, match="mutually exclusive"):
        attrib(default=1, factory=list)

    with pytest.raises(ValueError, match="must be a callable"):
        attrib(factory="not_callable")  # type: ignore[arg-type]


def test_attrib_conflicting_cmp_and_eq_order_raises_value_error():
    with pytest.raises(ValueError):
        attrib(cmp=True, eq=False)
