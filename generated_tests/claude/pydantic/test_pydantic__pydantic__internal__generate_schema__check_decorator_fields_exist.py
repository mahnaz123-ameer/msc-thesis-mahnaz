from types import SimpleNamespace

import pytest

from pydantic._internal._generate_schema import check_decorator_fields_exist


def make_dec(fields, check_fields=None, cls_ref='mod.Model', cls_var_name='validator'):
    return SimpleNamespace(
        info=SimpleNamespace(fields=tuple(fields), check_fields=check_fields),
        cls_ref=cls_ref,
        cls_var_name=cls_var_name,
    )


def test_all_fields_exist():
    decs = [make_dec(['a']), make_dec(['a', 'b'])]
    assert check_decorator_fields_exist(decs, ['a', 'b', 'c']) is None


def test_empty_decorators():
    assert check_decorator_fields_exist([], ['a']) is None


def test_empty_decorators_and_fields():
    assert check_decorator_fields_exist([], []) is None


def test_missing_field_raises():
    with pytest.raises(Exception) as exc_info:
        check_decorator_fields_exist([make_dec(['missing'])], ['a'])
    assert 'Decorators defined with incorrect fields' in str(exc_info.value)


def test_missing_field_error_type_and_code():
    with pytest.raises(Exception) as exc_info:
        check_decorator_fields_exist([make_dec(['x'])], ['a'])
    assert type(exc_info.value).__name__ == 'PydanticUserError'
    assert exc_info.value.code == 'decorator-missing-field'


def test_error_message_contains_cls_ref_and_var_name():
    dec = make_dec(['x'], cls_ref='my.module.MyModel', cls_var_name='check_x')
    with pytest.raises(Exception) as exc_info:
        check_decorator_fields_exist([dec], [])
    msg = str(exc_info.value)
    assert 'my.module.MyModel.check_x' in msg
    assert 'check_fields=False' in msg


def test_star_field_is_skipped():
    check_decorator_fields_exist([make_dec(['*'])], [])


def test_star_with_other_missing_fields_is_skipped():
    check_decorator_fields_exist([make_dec(['*', 'missing'])], ['a'])


def test_check_fields_false_skips():
    check_decorator_fields_exist([make_dec(['missing'], check_fields=False)], ['a'])


def test_check_fields_true_still_checks():
    with pytest.raises(Exception):
        check_decorator_fields_exist([make_dec(['missing'], check_fields=True)], ['a'])


def test_check_fields_none_still_checks():
    with pytest.raises(Exception):
        check_decorator_fields_exist([make_dec(['missing'], check_fields=None)], ['a'])


def test_partial_missing_field_raises():
    with pytest.raises(Exception):
        check_decorator_fields_exist([make_dec(['a', 'z'])], ['a', 'b'])


def test_second_decorator_fails():
    decs = [make_dec(['a']), make_dec(['nope'], cls_var_name='second')]
    with pytest.raises(Exception) as exc_info:
        check_decorator_fields_exist(decs, ['a'])
    assert 'second' in str(exc_info.value)


def test_fields_as_generator():
    decs = [make_dec(['a', 'b'])]
    check_decorator_fields_exist(decs, (f for f in ['a', 'b']))


def test_decorators_as_generator():
    decs = (d for d in [make_dec(['a'])])
    check_decorator_fields_exist(decs, ['a'])


def test_decorator_with_no_fields():
    check_decorator_fields_exist([make_dec([])], [])


def test_field_name_case_sensitive():
    with pytest.raises(Exception):
        check_decorator_fields_exist([make_dec(['A'])], ['a'])
