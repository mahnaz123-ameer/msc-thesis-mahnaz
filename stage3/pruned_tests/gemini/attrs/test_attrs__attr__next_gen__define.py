import pytest

from attr._make import attrib
from attr._next_gen import define
from attr.exceptions import FrozenInstanceError


def test_define_creates_class_with_equality_and_repr():
    @define
    class Vector:
        x: float
        y: float

    v1 = Vector(1.0, 2.0)
    v2 = Vector(1.0, 2.0)
    v3 = Vector(2.0, 1.0)

    assert v1 == v2
    assert v1 != v3
    assert repr(v1) == "Vector(x=1.0, y=2.0)"


def test_define_converter_and_validator_on_init_and_setattr():
    def positive(inst, attr, value):
        if value < 0:
            raise ValueError("must be non-negative")

    @define
    class Account:
        balance: int = attrib(converter=int, validator=positive)

    acct = Account("100")
    assert acct.balance == 100

    acct.balance = "250"
    assert acct.balance == 250

    with pytest.raises(ValueError, match="must be non-negative"):
        acct.balance = -5


def test_define_auto_exc_populates_args():
    @define
    class DomainError(Exception):
        code: int
        detail: str = "failed"

    err = DomainError(404, "not found")
    assert err.code == 404
    assert err.detail == "not found"
    assert err.args == (404, "not found")


def test_define_slots_false_and_kw_only():
    @define(slots=False, kw_only=True)
    class DictRecord:
        a: int
        b: str = "init"

    rec = DictRecord(b="custom", a=7)
    assert rec.a == 7
    assert rec.b == "custom"
    assert hasattr(rec, "__dict__")
    rec.dynamic_attr = True
    assert rec.dynamic_attr is True

    with pytest.raises(TypeError):
        DictRecord(7)  # type: ignore[misc]


def test_define_frozen_subclass_cannot_be_mutated():
    @define(frozen=True)
    class ImmutableBase:
        x: int

    @define
    class ImmutableChild(ImmutableBase):
        y: int = 0

    child = ImmutableChild(10, 20)
    with pytest.raises(FrozenInstanceError):
        child.x = 99  # type: ignore[misc]

    with pytest.raises(FrozenInstanceError):
        child.y = 99  # type: ignore[misc]


def test_define_inherited_frozen_with_on_setattr_raises_value_error():
    @define(frozen=True)
    class FrozenParent:
        x: int

    with pytest.raises(ValueError, match="Frozen classes can't use on_setattr"):

        @define(on_setattr=lambda inst, attr, val: val)
        class InvalidFrozenChild(FrozenParent):
            y: int = 1


def test_define_invalid_hash_and_cache_hash_raise_type_error():
    with pytest.raises(TypeError, match="Invalid value for hash"):

        @define(hash="yes")  # type: ignore[arg-type]
        class InvalidHashFlag:
            x: int = 1

    with pytest.raises(TypeError, match="cache_hash"):

        @define(cache_hash=True, eq=False)
        class InvalidCacheHash:
            x: int = 1
