import pytest

from pydantic._internal._model_construction import NoInitField


def test_default_call_returns_none():
    assert NoInitField() is None


def test_explicit_init_false_returns_none():
    assert NoInitField(init=False) is None


def test_init_true_is_not_checked_at_runtime():
    assert NoInitField(init=True) is None


def test_is_callable():
    assert callable(NoInitField)


def test_positional_argument_raises_type_error():
    with pytest.raises(TypeError):
        NoInitField(False)


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        NoInitField(default=1)
