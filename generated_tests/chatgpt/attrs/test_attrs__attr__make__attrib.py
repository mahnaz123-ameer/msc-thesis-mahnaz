import pytest
from attr._make import attrib


def test_attrib_returns_counting_attribute():
    attribute = attrib()

    assert attribute is not None


def test_default_value_is_stored():
    attribute = attrib(default=10)

    assert attribute.default == 10


def test_default_none_is_supported():
    attribute = attrib(default=None)

    assert attribute.default is None


def test_default_string_is_supported():
    attribute = attrib(default="hello")

    assert attribute.default == "hello"


def test_default_list_is_supported():
    default_value = [1, 2, 3]
    attribute = attrib(default=default_value)

    assert attribute.default is default_value


def test_default_dictionary_is_supported():
    default_value = {"name": "Alice"}
    attribute = attrib(default=default_value)

    assert attribute.default is default_value


def test_factory_creates_default_factory():
    factory = list
    attribute = attrib(factory=factory)

    assert callable(attribute.default.factory)
    assert attribute.default.factory is factory


def test_factory_with_lambda():
    factory = lambda: 42
    attribute = attrib(factory=factory)

    assert attribute.default.factory is factory
    assert attribute.default.factory() == 42


def test_factory_with_default_raises_value_error():
    with pytest.raises(ValueError, match="mutually exclusive"):
        attrib(default=10, factory=list)


def test_non_callable_factory_raises_type_error():
    with pytest.raises(TypeError, match="must be a callable"):
        attrib(factory=123)


def test_none_factory_is_allowed():
    attribute = attrib(factory=None)

    assert attribute.default is not None


def test_validator_is_stored():
    validator = lambda instance, attribute, value: None
    result = attrib(validator=validator)

    assert result.validator is validator


def test_validator_list_is_combined():
    validator1 = lambda instance, attribute, value: None
    validator2 = lambda instance, attribute, value: None

    result = attrib(validator=[validator1, validator2])

    assert callable(result.validator)


def test_validator_tuple_is_combined():
    validator1 = lambda instance, attribute, value: None
    validator2 = lambda instance, attribute, value: None

    result = attrib(validator=(validator1, validator2))

    assert callable(result.validator)


def test_none_validator_is_allowed():
    attribute = attrib(validator=None)

    assert attribute.validator is None


def test_repr_defaults_to_true():
    attribute = attrib()

    assert attribute.repr is True


def test_repr_can_be_disabled():
    attribute = attrib(repr=False)

    assert attribute.repr is False


def test_repr_can_be_custom_callable():
    repr_function = lambda value: str(value)
    attribute = attrib(repr=repr_function)

    assert attribute.repr is repr_function


def test_init_defaults_to_true():
    attribute = attrib()

    assert attribute.init is True


def test_init_can_be_disabled():
    attribute = attrib(init=False)

    assert attribute.init is False


def test_hash_defaults_to_none():
    attribute = attrib()

    assert attribute.hash is None


@pytest.mark.parametrize("hash_value", [True, False, None])
def test_valid_hash_values(hash_value):
    attribute = attrib(hash=hash_value)

    assert attribute.hash is hash_value


@pytest.mark.parametrize("hash_value", [0, 1, "yes", [], {}, object()])
def test_invalid_hash_values_raise_type_error(hash_value):
    with pytest.raises(TypeError, match="Invalid value for hash"):
        attrib(hash=hash_value)


def test_metadata_defaults_to_empty_dictionary():
    attribute = attrib()

    assert attribute.metadata == {}


def test_metadata_is_preserved():
    metadata = {"description": "User name", "required": True}
    attribute = attrib(metadata=metadata)

    assert attribute.metadata == metadata


def test_metadata_dictionary_is_preserved_by_identity():
    metadata = {"key": "value"}
    attribute = attrib(metadata=metadata)

    assert attribute.metadata is metadata


def test_empty_metadata_is_supported():
    attribute = attrib(metadata={})

    assert attribute.metadata == {}


def test_metadata_none_becomes_empty_dictionary():
    attribute = attrib(metadata=None)

    assert attribute.metadata == {}


def test_type_is_stored():
    attribute = attrib(type=int)

    assert attribute.type is int


def test_type_can_be_none():
    attribute = attrib(type=None)

    assert attribute.type is None


def test_converter_is_stored():
    converter = int
    attribute = attrib(converter=converter)

    assert attribute.converter is converter


def test_converter_list_is_combined():
    converter1 = lambda value: value + 1
    converter2 = lambda value: value * 2

    attribute = attrib(converter=[converter1, converter2])

    assert callable(attribute.converter)
    assert attribute.converter(3) == 8


def test_converter_tuple_is_combined():
    converter1 = lambda value: value + 1
    converter2 = lambda value: value * 2

    attribute = attrib(converter=(converter1, converter2))

    assert callable(attribute.converter)
    assert attribute.converter(3) == 8


def test_none_converter_is_allowed():
    attribute = attrib(converter=None)

    assert attribute.converter is None


def test_false_converter_is_preserved():
    attribute = attrib(converter=False)

    assert attribute.converter is False


def test_kw_only_defaults_to_none():
    attribute = attrib()

    assert attribute.kw_only is None


@pytest.mark.parametrize("kw_only", [True, False, None])
def test_kw_only_accepts_supported_values(kw_only):
    attribute = attrib(kw_only=kw_only)

    assert attribute.kw_only is kw_only


def test_eq_defaults_to_none():
    attribute = attrib()

    assert attribute.eq is None


def test_eq_can_be_true():
    attribute = attrib(eq=True)

    assert attribute.eq is True


def test_eq_can_be_false():
    attribute = attrib(eq=False)

    assert attribute.eq is False


def test_eq_accepts_custom_callable():
    eq_function = lambda value: value
    attribute = attrib(eq=eq_function)

    assert attribute.eq is eq_function


def test_order_defaults_to_none():
    attribute = attrib()

    assert attribute.order is None


def test_order_can_be_true():
    attribute = attrib(order=True)

    assert attribute.order is True


def test_order_can_be_false():
    attribute = attrib(order=False)

    assert attribute.order is False


def test_order_accepts_custom_callable():
    order_function = lambda value: value
    attribute = attrib(order=order_function)

    assert attribute.order is order_function


def test_cmp_can_be_true():
    attribute = attrib(cmp=True)

    assert attribute is not None


def test_cmp_can_be_false():
    attribute = attrib(cmp=False)

    assert attribute is not None


def test_cmp_accepts_custom_callable():
    cmp_function = lambda value: value
    attribute = attrib(cmp=cmp_function)

    assert attribute is not None


def test_cmp_and_eq_conflict_raises_type_error():
    with pytest.raises(TypeError):
        attrib(cmp=True, eq=True)


def test_cmp_and_order_conflict_raises_type_error():
    with pytest.raises(TypeError):
        attrib(cmp=True, order=True)


def test_on_setattr_is_stored():
    hook = lambda instance, attribute, value: value
    attribute = attrib(on_setattr=hook)

    assert attribute.on_setattr is hook


def test_on_setattr_list_is_combined():
    hook1 = lambda instance, attribute, value: value
    hook2 = lambda instance, attribute, value: value

    attribute = attrib(on_setattr=[hook1, hook2])

    assert callable(attribute.on_setattr)


def test_on_setattr_tuple_is_combined():
    hook1 = lambda instance, attribute, value: value
    hook2 = lambda instance, attribute, value: value

    attribute = attrib(on_setattr=(hook1, hook2))

    assert callable(attribute.on_setattr)


def test_on_setattr_none_is_allowed():
    attribute = attrib(on_setattr=None)

    assert attribute.on_setattr is None


def test_alias_is_stored():
    attribute = attrib(alias="user_name")

    assert attribute.alias == "user_name"


def test_alias_can_be_none():
    attribute = attrib(alias=None)

    assert attribute.alias is None


def test_alias_can_be_empty_string():
    attribute = attrib(alias="")

    assert attribute.alias == ""


def test_all_arguments_can_be_combined():
    validator = lambda instance, attribute, value: None
    converter = str
    metadata = {"description": "Combined field"}
    hook = lambda instance, attribute, value: value

    attribute = attrib(
        default="hello",
        validator=validator,
        repr=False,
        hash=True,
        init=False,
        metadata=metadata,
        type=str,
        converter=converter,
        kw_only=True,
        eq=True,
        order=True,
        on_setattr=hook,
        alias="display_name",
    )

    assert attribute.default == "hello"
    assert attribute.validator is validator
    assert attribute.repr is False
    assert attribute.hash is True
    assert attribute.init is False
    assert attribute.metadata is metadata
    assert attribute.type is str
    assert attribute.converter is converter
    assert attribute.kw_only is True
    assert attribute.eq is True
    assert attribute.order is True
    assert attribute.on_setattr is hook
    assert attribute.alias == "display_name"


def test_empty_validator_list_is_preserved_as_none_or_callable():
    attribute = attrib(validator=[])

    assert attribute.validator is None or callable(attribute.validator)


def test_empty_converter_list_is_preserved():
    attribute = attrib(converter=[])

    assert attribute.converter == []


def test_empty_on_setattr_list_is_combined():
    attribute = attrib(on_setattr=[])

    assert callable(attribute.on_setattr)


def test_factory_and_metadata_can_be_combined():
    metadata = {"category": "collection"}
    attribute = attrib(factory=list, metadata=metadata)

    assert attribute.default.factory is list
    assert attribute.metadata is metadata


def test_factory_is_not_called_when_attrib_is_created():
    calls = []

    def factory():
        calls.append("called")
        return []

    attrib(factory=factory)

    assert calls == []


def test_invalid_factory_string_raises_type_error():
    with pytest.raises(TypeError, match="must be a callable"):
        attrib(factory="not callable")


def test_invalid_factory_list_raises_type_error():
    with pytest.raises(TypeError, match="must be a callable"):
        attrib(factory=[])


def test_validator_exception_is_not_triggered_during_attrib_creation():
    def validator(instance, attribute, value):
        raise ValueError("validation failed")

    result = attrib(validator=validator)

    assert result.validator is validator


def test_converter_exception_is_not_triggered_during_attrib_creation():
    def converter(value):
        raise ValueError("conversion failed")

    result = attrib(converter=converter)

    assert result.converter is converter


def test_default_and_factory_none_are_compatible():
    attribute = attrib(default=10, factory=None)

    assert attribute.default == 10


def test_attribute_can_be_created_with_positional_default():
    attribute = attrib(10)

    assert attribute.default == 10


def test_attribute_can_be_created_with_positional_validator():
    validator = lambda instance, attribute, value: None
    attribute = attrib(10, validator)

    assert attribute.default == 10
    assert attribute.validator is validator
