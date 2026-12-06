from fastapi.routing import serialize_response
import asyncio

def serialize(**kwargs):
    return asyncio.run(serialize_response(**kwargs))


def test_none_response_is_preserved():
    assert serialize(response_content=None) is None


def test_string_response_is_preserved():
    assert serialize(response_content="hello") == "hello"


def test_integer_response_is_preserved():
    assert serialize(response_content=42) == 42


def test_boolean_response_is_preserved():
    assert serialize(response_content=True) is True


def test_list_response_is_preserved():
    assert serialize(response_content=[1, "two", None]) == [1, "two", None]


def test_nested_mapping_response_is_preserved():
    data = {"items": [{"id": 1}], "active": True}
    assert serialize(response_content=data) == data


def test_empty_mapping_response_is_preserved():
    assert serialize(response_content={}) == {}


def test_alias_flag_does_not_change_unvalidated_response():
    data = {"field_name": "value"}
    assert serialize(response_content=data, by_alias=False) == data


def test_exclude_flags_do_not_change_unvalidated_mapping():
    data = {"value": None, "count": 0}
    assert serialize(response_content=data, exclude_none=True, exclude_unset=True) == data


def test_dump_json_still_serializes_unvalidated_data():
    assert serialize(response_content={"ok": True}, dump_json=True) == {"ok": True}
