import pytest

from pydantic._internal._known_annotated_metadata import check_metadata


def test_all_allowed_passes():
    assert check_metadata({'gt': 1, 'lt': 5}, ['gt', 'lt', 'ge'], int) is None


def test_empty_metadata_passes():
    check_metadata({}, [], int)
    check_metadata({}, ['gt'], int)


def test_unknown_key_raises_type_error():
    with pytest.raises(TypeError) as exc_info:
        check_metadata({'max_length': 3}, ['gt'], int)
    msg = str(exc_info.value)
    assert 'cannot be applied to' in msg
    assert "'max_length'" in msg
    assert repr(int) in msg


def test_empty_allowed_with_metadata_raises():
    with pytest.raises(TypeError):
        check_metadata({'gt': 1}, [], str)


def test_multiple_unknown_keys_listed():
    with pytest.raises(TypeError) as exc_info:
        check_metadata({'a': 1, 'b': 2, 'gt': 3}, ['gt'], float)
    msg = str(exc_info.value)
    assert "'a'" in msg
    assert "'b'" in msg
    assert "'gt'" not in msg


def test_source_type_repr_used():
    class Custom:
        def __repr__(self):
            return '<CustomRepr>'

    with pytest.raises(TypeError, match='<CustomRepr>'):
        check_metadata({'x': 1}, [], Custom())


def test_source_type_string_repr():
    with pytest.raises(TypeError, match="'my_type'"):
        check_metadata({'x': 1}, [], 'my_type')


def test_allowed_as_set_and_generator():
    check_metadata({'a': 1}, {'a', 'b'}, int)
    check_metadata({'a': 1}, (k for k in ['a']), int)


def test_allowed_as_string_iterates_chars():
    # a string is iterable of characters
    check_metadata({'a': 1}, 'abc', int)
    with pytest.raises(TypeError):
        check_metadata({'ab': 1}, 'abc', int)


def test_values_do_not_matter():
    check_metadata({'gt': None}, ['gt'], int)


def test_message_prefix():
    with pytest.raises(TypeError, match=r'^The following constraints cannot be applied to'):
        check_metadata({'z': 0}, ['y'], bytes)
