import pytest
from httpx._content import encode_json


def test_encode_json_basic_dict():
    data = {"key": "value"}
    headers, stream = encode_json(data)

    assert headers["Content-Type"] == "application/json"
    assert headers["Content-Length"] == str(len(b'{"key":"value"}'))
    
    body = b"".join(stream)
    assert body == b'{"key":"value"}'


def test_encode_json_list():
    data = [1, 2, 3]
    headers, stream = encode_json(data)

    assert headers["Content-Type"] == "application/json"
    assert headers["Content-Length"] == str(len(b'[1,2,3]'))
    
    body = b"".join(stream)
    assert body == b'[1,2,3]'


def test_encode_json_primitive_types():
    # JSON allows top-level primitives like strings, numbers, booleans, null
    for data, expected in [("hello", b'"hello"'), (123, b'123'), (True, b'true'), (None, b'null')]:
        headers, stream = encode_json(data)
        assert headers["Content-Type"] == "application/json"
        assert headers["Content-Length"] == str(len(expected))
        assert b"".join(stream) == expected


def test_encode_json_unicode_characters():
    # ensure_ascii=False should keep unicode characters unescaped
    data = {"greeting": "你好"}
    headers, stream = encode_json(data)

    body = b"".join(stream)
    # "你好" in utf-8 is b'\xe4\xbd\xa0\xe5\xa5\xbd'
    expected = '{"greeting":"你好"}'.encode("utf-8")
    assert body == expected
    assert headers["Content-Length"] == str(len(expected))


def test_encode_json_compact_separators():
    # Verify that separators=(",", ":") are used (no spaces around comma or colon)
    data = {"a": 1, "b": [2, 3]}
    headers, stream = encode_json(data)
    
    body = b"".join(stream)
    assert body == b'{"a":1,"b":[2,3]}'


def test_encode_json_allow_nan_false():
    # allow_nan=False should raise ValueError for float('nan'), float('inf'), etc.
    with pytest.raises(ValueError):
        encode_json({"value": float("nan")})

    with pytest.raises(ValueError):
        encode_json({"value": float("inf")})

    with pytest.raises(ValueError):
        encode_json({"value": float("-inf")})


def test_encode_json_invalid_type():
    # Unserializable types like a function or custom object should raise TypeError (from json.dumps)
    with pytest.raises(TypeError):
        encode_json({"func": lambda x: x})
