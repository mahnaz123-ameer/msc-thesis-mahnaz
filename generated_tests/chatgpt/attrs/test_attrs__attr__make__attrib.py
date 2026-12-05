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




























































