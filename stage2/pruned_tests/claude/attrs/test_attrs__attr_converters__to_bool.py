import pytest

from attr.converters import to_bool


@pytest.mark.parametrize("val", [True, "true", "t", "yes", "y", "on", "1", 1])
def test_to_bool_true_values(val):
    assert to_bool(val) is True


@pytest.mark.parametrize("val", [False, "false", "f", "no", "n", "off", "0", 0])
def test_to_bool_false_values(val):
    assert to_bool(val) is False


@pytest.mark.parametrize("val", ["TRUE", "True", "YeS", "Y", "ON", "T"])
def test_to_bool_true_case_insensitive(val):
    assert to_bool(val) is True


@pytest.mark.parametrize("val", ["FALSE", "False", "No", "N", "OFF", "F"])
def test_to_bool_false_case_insensitive(val):
    assert to_bool(val) is False


def test_to_bool_float_one_is_true():
    # 1.0 == 1 so it is in the tuple
    assert to_bool(1.0) is True


def test_to_bool_float_zero_is_false():
    assert to_bool(0.0) is False


@pytest.mark.parametrize(
    "val", ["", " ", "maybe", "2", "-1", "truee", "yes ", " no", "enabled"]
)
def test_to_bool_invalid_strings(val):
    with pytest.raises(ValueError):
        to_bool(val)


@pytest.mark.parametrize("val", [2, -1, 0.5, None, [], {}, (), object()])
def test_to_bool_invalid_non_strings(val):
    with pytest.raises(ValueError):
        to_bool(val)


def test_to_bool_error_message_contains_repr():
    with pytest.raises(ValueError, match=r"Cannot convert value to bool: 'maybe'"):
        to_bool("maybe")


def test_to_bool_error_message_uses_lowercased_value():
    with pytest.raises(ValueError) as exc:
        to_bool("MAYBE")
    assert "'maybe'" in str(exc.value)


def test_to_bool_error_message_for_none():
    with pytest.raises(ValueError, match="None"):
        to_bool(None)


def test_to_bool_returns_bool_type():
    assert type(to_bool("yes")) is bool
    assert type(to_bool("no")) is bool
