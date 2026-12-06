import pytest

from pydantic._internal._config import prepare_config


def test_none_returns_empty_dict():
    result = prepare_config(None)
    assert result == {}
    assert isinstance(result, dict)


def test_none_returns_new_dict_each_time():
    first = prepare_config(None)
    second = prepare_config(None)
    assert first is not second


def test_dict_contents_are_preserved():
    config = {"strict": True, "title": "Model"}
    result = prepare_config(config)
    assert result == {"strict": True, "title": "Model"}


def test_returns_copy_not_same_object():
    config = {"strict": True}
    result = prepare_config(config)
    assert result is not config


def test_mutating_result_does_not_change_input():
    config = {"strict": True}
    result = prepare_config(config)
    result["strict"] = False
    result["extra"] = "forbid"
    assert config == {"strict": True}


def test_mutating_input_does_not_change_result():
    config = {"strict": True}
    result = prepare_config(config)
    config["title"] = "Changed"
    assert "title" not in result


def test_empty_dict_returns_empty_copy():
    config = {}
    result = prepare_config(config)
    assert result == {}
    assert result is not config


def test_copy_is_shallow():
    nested = {"a": 1}
    config = {"json_schema_extra": nested}
    result = prepare_config(config)
    assert result["json_schema_extra"] is nested


def test_unknown_keys_are_kept():
    config = {"not_a_real_option": 123}
    result = prepare_config(config)
    assert result == {"not_a_real_option": 123}


def test_integer_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        prepare_config(42)


def test_string_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        prepare_config("strict=True")


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        prepare_config()
