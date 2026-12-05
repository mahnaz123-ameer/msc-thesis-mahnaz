import pytest

import attr
from attr.validators import get_disabled


@pytest.fixture(autouse=True)
def restore_validators():
    prev = attr.validators.get_disabled()
    yield
    attr.validators.set_disabled(prev)


def test_default_is_false():
    attr.validators.set_disabled(False)
    assert get_disabled() is False


def test_returns_bool():
    assert isinstance(get_disabled(), bool)


def test_true_after_set_disabled_true():
    attr.validators.set_disabled(True)
    assert get_disabled() is True


def test_false_after_reenable():
    attr.validators.set_disabled(True)
    attr.validators.set_disabled(False)
    assert get_disabled() is False


def test_true_inside_disabled_context():
    with attr.validators.disabled():
        assert get_disabled() is True
    assert get_disabled() is False


def test_reflects_set_run_validators():
    attr.set_run_validators(False)
    assert get_disabled() is True
    attr.set_run_validators(True)
    assert get_disabled() is False


def test_repeated_calls_consistent():
    assert get_disabled() == get_disabled()


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        get_disabled(True)
