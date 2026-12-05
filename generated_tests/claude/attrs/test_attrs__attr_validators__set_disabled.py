import pytest

import attr
from attr.validators import set_disabled


@pytest.fixture(autouse=True)
def restore_validators():
    prev = attr.validators.get_disabled()
    yield
    attr.validators.set_disabled(prev)


@attr.s
class C:
    x = attr.ib(validator=attr.validators.instance_of(int))


def test_disable_validators():
    set_disabled(True)
    assert attr.validators.get_disabled() is True
    assert C("x").x == "x"


def test_enable_validators():
    set_disabled(True)
    set_disabled(False)
    assert attr.validators.get_disabled() is False
    with pytest.raises(TypeError):
        C("x")


def test_idempotent():
    set_disabled(True)
    set_disabled(True)
    assert attr.validators.get_disabled() is True
    set_disabled(False)
    set_disabled(False)
    assert attr.validators.get_disabled() is False


def test_returns_none():
    assert set_disabled(False) is None


def test_affects_run_validators_flag():
    set_disabled(True)
    assert attr.get_run_validators() is False
    set_disabled(False)
    assert attr.get_run_validators() is True


def test_valid_values_still_work_when_disabled():
    set_disabled(True)
    assert C(5).x == 5


def test_truthy_non_bool_value_disables():
    # the value is negated, so any truthy value disables validators
    set_disabled(1)
    assert attr.validators.get_disabled() is True


def test_falsy_non_bool_value_enables():
    set_disabled(True)
    set_disabled(None)
    assert attr.validators.get_disabled() is False


def test_missing_argument_raises():
    with pytest.raises(TypeError):
        set_disabled()
