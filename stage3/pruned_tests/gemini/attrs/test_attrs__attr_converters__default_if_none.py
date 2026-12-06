import pytest

from attr._make import Factory
from attr.converters import default_if_none


def test_default_if_none_with_static_default():
    conv = default_if_none(default="fallback")

    assert conv(None) == "fallback"
    assert conv("value") == "value"
    assert conv(0) == 0
    assert conv("") == ""
    assert conv(False) is False


def test_default_if_none_with_factory_produces_fresh_instances():
    conv = default_if_none(factory=list)

    first = conv(None)
    second = conv(None)

    assert first == []
    assert second == []
    assert first is not second
    assert conv(["existing"]) == ["existing"]


def test_default_if_none_with_factory_object():
    counter = {"n": 0}

    def next_id():
        counter["n"] += 1
        return counter["n"]

    conv = default_if_none(default=Factory(next_id))

    assert conv(None) == 1
    assert conv(None) == 2
    assert conv(99) == 99
    assert counter["n"] == 2


def test_default_if_none_missing_or_both_arguments_raise_type_error():
    with pytest.raises(TypeError, match="Must pass either `default` or `factory`\\."):
        default_if_none()

    with pytest.raises(TypeError, match="but not both"):
        default_if_none(default="a", factory=list)


def test_default_if_none_factory_with_takes_self_raises_value_error():
    factory_with_self = Factory(lambda self: 1, takes_self=True)

    with pytest.raises(ValueError, match="`takes_self` is not supported"):
        default_if_none(default=factory_with_self)


def test_default_if_none_non_callable_factory_raises_on_none_input():
    conv = default_if_none(factory="not_callable")  # type: ignore[arg-type]

    assert conv("kept") == "kept"
    with pytest.raises(TypeError):
        conv(None)
