import pytest

import attr
from attr.validators import disabled


@pytest.fixture(autouse=True)
def restore_validators():
    prev = attr.validators.get_disabled()
    yield
    attr.validators.set_disabled(prev)


@attr.s
class C:
    x = attr.ib(validator=attr.validators.instance_of(int))


def test_validators_disabled_inside_context():
    with disabled():
        assert attr.validators.get_disabled() is True


def test_validators_reenabled_after_context():
    assert attr.validators.get_disabled() is False
    with disabled():
        pass
    assert attr.validators.get_disabled() is False


def test_invalid_value_accepted_inside_context():
    with disabled():
        c = C("not an int")
    assert c.x == "not an int"


def test_invalid_value_rejected_outside_context():
    with disabled():
        pass
    with pytest.raises(TypeError):
        C("not an int")


def test_state_restored_after_exception():
    with pytest.raises(RuntimeError):
        with disabled():
            raise RuntimeError("boom")
    assert attr.validators.get_disabled() is False


def test_exception_is_not_swallowed():
    with pytest.raises(KeyError):
        with disabled():
            raise KeyError("k")


def test_nested_contexts_restore_correctly():
    with disabled():
        with disabled():
            assert attr.validators.get_disabled() is True
        assert attr.validators.get_disabled() is True
    assert attr.validators.get_disabled() is False


def test_preserves_previously_disabled_state():
    attr.validators.set_disabled(True)
    with disabled():
        assert attr.validators.get_disabled() is True
    assert attr.validators.get_disabled() is True


def test_yields_none():
    with disabled() as value:
        assert value is None


def test_can_be_used_multiple_times():
    for _ in range(3):
        with disabled():
            assert attr.validators.get_disabled() is True
        assert attr.validators.get_disabled() is False


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        disabled(True)
