import json
import math

import pytest
from httpx._content import encode_json


def _read(stream):
    return b"".join(stream)


def test_encode_json_dict():
    headers, stream = encode_json({"a": 1, "b": "two"})
    body = _read(stream)
    assert body == b'{"a":1,"b":"two"}'
    assert headers == {"Content-Length": str(len(body)), "Content-Type": "application/json"}


def test_encode_json_compact_separators():
    _, stream = encode_json({"key": [1, 2, 3]})
    body = _read(stream)
    assert b" " not in body
    assert body == b'{"key":[1,2,3]}'


def test_encode_json_list():
    _, stream = encode_json([1, "x", None, True, False])
    assert _read(stream) == b'[1,"x",null,true,false]'


def test_encode_json_round_trip():
    data = {"nested": {"list": [1, 2.5, {"z": None}]}, "flag": True}
    _, stream = encode_json(data)
    assert json.loads(_read(stream)) == data


def test_encode_json_non_ascii_not_escaped():
    headers, stream = encode_json({"name": "café"})
    body = _read(stream)
    assert body == '{"name":"café"}'.encode("utf-8")
    assert b"\\u00e9" not in body
    assert headers["Content-Length"] == str(len(body))


def test_encode_json_content_length_counts_bytes():
    headers, stream = encode_json("☃")
    body = _read(stream)
    assert body == '"☃"'.encode("utf-8")
    assert headers["Content-Length"] == "5"


def test_encode_json_empty_dict():
    headers, stream = encode_json({})
    assert _read(stream) == b"{}"
    assert headers["Content-Length"] == "2"


def test_encode_json_empty_list():
    _, stream = encode_json([])
    assert _read(stream) == b"[]"


def test_encode_json_none():
    headers, stream = encode_json(None)
    assert _read(stream) == b"null"
    assert headers["Content-Length"] == "4"


def test_encode_json_scalar_values():
    _, s1 = encode_json(42)
    _, s2 = encode_json("hello")
    _, s3 = encode_json(True)
    assert _read(s1) == b"42"
    assert _read(s2) == b'"hello"'
    assert _read(s3) == b"true"


def test_encode_json_content_type():
    headers, _ = encode_json({"x": 1})
    assert headers["Content-Type"] == "application/json"


def test_encode_json_nan_raises_value_error():
    with pytest.raises(ValueError):
        encode_json({"value": float("nan")})


def test_encode_json_infinity_raises_value_error():
    with pytest.raises(ValueError):
        encode_json([math.inf])


def test_encode_json_negative_infinity_raises_value_error():
    with pytest.raises(ValueError):
        encode_json(-math.inf)


def test_encode_json_unserializable_object_raises_type_error():
    with pytest.raises(TypeError):
        encode_json({"obj": object()})


def test_encode_json_set_raises_type_error():
    with pytest.raises(TypeError):
        encode_json({1, 2, 3})


def test_encode_json_bytes_raises_type_error():
    with pytest.raises(TypeError):
        encode_json(b"raw")
