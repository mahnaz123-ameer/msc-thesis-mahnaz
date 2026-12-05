import pytest

import attr
from attr import Factory, NOTHING
from attr.exceptions import DefaultAlreadySetError

from attr._make import attrib


# ---------- Defaults of the returned object ----------

def test_default_values_of_counting_attr():
    a = attrib()
    assert a._default is NOTHING
    assert a._validator is None
    assert a.repr is True
    assert a.hash is None
    assert a.init is True
    assert a.metadata == {}
    assert a.type is None
    assert a.converter is None
    assert a.kw_only is None
    assert a.on_setattr is None
    assert a.alias is None


def test_default_eq_and_order_are_true_without_keys():
    a = attrib()
    assert a.eq is True
    assert a.eq_key is None
    assert a.order is True
    assert a.order_key is None


def test_counter_increases_with_each_call():
    a = attrib()
    b = attrib()
    c = attrib()
    assert a.counter < b.counter < c.counter


def test_simple_values_are_passed_through():
    def v(inst, att, val):
        pass

    def conv(x):
        return x

    a = attrib(
        default=5, validator=v, repr=False, hash=True, init=False,
        type=int, converter=conv, kw_only=True, alias="xx",
    )
    assert a._default == 5
    assert a._validator is v
    assert a.repr is False
    assert a.hash is True
    assert a.init is False
    assert a.type is int
    assert a.converter is conv
    assert a.kw_only is True
    assert a.alias == "xx"


def test_positional_arguments_follow_signature_order():
    a = attrib(1, None, False)
    assert a._default == 1
    assert a._validator is None
    assert a.repr is False


def test_repr_accepts_callable():
    a = attrib(repr=lambda v: "***")
    assert callable(a.repr)


def test_none_default_is_kept():
    assert attrib(default=None)._default is None


# ---------- metadata ----------

def test_metadata_defaults_to_new_empty_dict_each_time():
    a = attrib()
    b = attrib()
    assert a.metadata == {} and b.metadata == {}
    assert a.metadata is not b.metadata


def test_metadata_is_stored_as_given():
    md = {"unit": "cm"}
    a = attrib(metadata=md)
    assert a.metadata is md


def test_empty_metadata_dict_is_kept():
    md = {}
    assert attrib(metadata=md).metadata is md


# ---------- hash ----------

@pytest.mark.parametrize("value", [True, False, None])
def test_valid_hash_values(value):
    assert attrib(hash=value).hash is value


@pytest.mark.parametrize("value", [1, 0, "yes", "", [], object()])
def test_invalid_hash_values_raise_type_error(value):
    with pytest.raises(TypeError, match="Invalid value for hash"):
        attrib(hash=value)


# ---------- factory ----------

def test_factory_is_wrapped_in_factory_object():
    a = attrib(factory=list)
    assert isinstance(a._default, Factory)
    assert a._default.factory is list
    assert a._default.takes_self is False


def test_factory_and_default_are_mutually_exclusive():
    with pytest.raises(ValueError, match="mutually exclusive"):
        attrib(default=[], factory=list)


def test_factory_and_none_default_are_mutually_exclusive():
    with pytest.raises(ValueError, match="mutually exclusive"):
        attrib(default=None, factory=list)


@pytest.mark.parametrize("value", [1, "list", [], {}])
def test_non_callable_factory_raises_value_error(value):
    with pytest.raises(ValueError, match="must be a callable"):
        attrib(factory=value)


def test_factory_none_means_no_factory():
    assert attrib(factory=None)._default is NOTHING


def test_factory_lambda_is_accepted():
    a = attrib(factory=lambda: {"k": 1})
    assert a._default.factory() == {"k": 1}


# ---------- eq / order / cmp ----------

def test_eq_false_makes_order_false():
    a = attrib(eq=False)
    assert a.eq is False
    assert a.order is False


def test_eq_true_order_false():
    a = attrib(eq=True, order=False)
    assert a.eq is True
    assert a.order is False


def test_eq_false_order_true_raises_value_error():
    with pytest.raises(ValueError, match="order"):
        attrib(eq=False, order=True)


def test_eq_callable_becomes_key():
    a = attrib(eq=str.lower)
    assert a.eq is True
    assert a.eq_key is str.lower
    assert a.order is True
    assert a.order_key is str.lower


def test_order_callable_becomes_key():
    a = attrib(order=abs)
    assert a.eq is True
    assert a.eq_key is None
    assert a.order is True
    assert a.order_key is abs


def test_cmp_false_sets_eq_and_order_false():
    a = attrib(cmp=False)
    assert a.eq is False
    assert a.order is False


def test_cmp_true_sets_eq_and_order_true():
    a = attrib(cmp=True)
    assert a.eq is True
    assert a.order is True


def test_cmp_callable_sets_both_keys():
    a = attrib(cmp=abs)
    assert (a.eq, a.eq_key, a.order, a.order_key) == (True, abs, True, abs)


def test_cmp_mixed_with_eq_raises_value_error():
    with pytest.raises(ValueError, match="Don't mix"):
        attrib(cmp=True, eq=True)


def test_cmp_mixed_with_order_raises_value_error():
    with pytest.raises(ValueError, match="Don't mix"):
        attrib(cmp=False, order=False)


# ---------- validator sugar ----------

def test_validator_list_is_wrapped_with_and():
    calls = []

    def v1(inst, att, val):
        calls.append("v1")

    def v2(inst, att, val):
        calls.append("v2")

    a = attrib(validator=[v1, v2])
    assert a._validator is not None
    assert not isinstance(a._validator, list)
    a._validator(None, None, 1)
    assert calls == ["v1", "v2"]


def test_validator_tuple_is_wrapped_with_and():
    a = attrib(validator=(attr.validators.instance_of(int),))
    assert not isinstance(a._validator, tuple)


def test_empty_validator_list_is_left_unchanged():
    v = []
    assert attrib(validator=v)._validator is v


def test_single_validator_is_not_wrapped():
    v = attr.validators.instance_of(int)
    assert attrib(validator=v)._validator is v


# ---------- converter sugar ----------

def test_converter_list_is_piped_in_order():
    a = attrib(converter=[str.strip, int, lambda x: x * 2])
    assert a.converter(" 21 ") == 42


def test_converter_tuple_is_piped():
    a = attrib(converter=(int, str))
    assert a.converter(7.9) == "7"


def test_empty_converter_list_is_left_unchanged():
    c = []
    assert attrib(converter=c).converter is c


def test_single_converter_is_not_wrapped():
    assert attrib(converter=int).converter is int


# ---------- on_setattr sugar ----------

def test_on_setattr_list_is_piped():
    a = attrib(on_setattr=[attr.setters.convert, attr.setters.validate])
    assert callable(a.on_setattr)
    assert not isinstance(a.on_setattr, list)


def test_on_setattr_empty_list_is_still_wrapped():
    a = attrib(on_setattr=[])
    assert callable(a.on_setattr)


def test_single_on_setattr_is_not_wrapped():
    assert attrib(on_setattr=attr.setters.frozen).on_setattr is attr.setters.frozen


# ---------- Decorators on the returned object ----------

def test_validator_decorator_adds_validator():
    a = attrib()

    def v(inst, att, val):
        pass

    assert a.validator(v) is v
    assert a._validator is v


def test_validator_decorator_combines_with_existing():
    calls = []
    a = attrib(validator=lambda i, at, v: calls.append("first"))

    @a.validator
    def second(inst, att, val):
        calls.append("second")

    a._validator(None, None, 0)
    assert calls == ["first", "second"]


def test_default_decorator_sets_takes_self_factory():
    a = attrib()

    def d(self):
        return 1

    assert a.default(d) is d
    assert isinstance(a._default, Factory)
    assert a._default.takes_self is True


def test_default_decorator_after_default_raises():
    a = attrib(default=1)
    with pytest.raises(DefaultAlreadySetError):
        a.default(lambda self: 2)


def test_default_decorator_after_factory_raises():
    a = attrib(factory=list)
    with pytest.raises(DefaultAlreadySetError):
        a.default(lambda self: 2)


# ---------- Integration with attr.s ----------

def test_attribute_order_follows_definition():
    @attr.s
    class C:
        b = attrib()
        a = attrib()

    assert [f.name for f in attr.fields(C)] == ["b", "a"]


def test_default_used_in_generated_init():
    @attr.s
    class C:
        x = attrib(default=3)

    assert C().x == 3
    assert C(9).x == 9


def test_required_attribute_without_default():
    @attr.s
    class C:
        x = attrib()

    with pytest.raises(TypeError):
        C()


def test_factory_creates_new_object_per_instance():
    @attr.s
    class C:
        items = attrib(factory=list)

    a, b = C(), C()
    a.items.append(1)
    assert b.items == []


def test_validator_list_runs_on_init():
    @attr.s
    class C:
        x = attrib(validator=[attr.validators.instance_of(int),
                              attr.validators.gt(0)])

    assert C(5).x == 5
    with pytest.raises(TypeError):
        C("5")
    with pytest.raises(ValueError):
        C(0)


def test_converter_list_runs_on_init():
    @attr.s
    class C:
        x = attrib(converter=[str.strip, int])

    assert C(" 12 ").x == 12


def test_init_false_excludes_from_init():
    @attr.s
    class C:
        x = attrib(init=False, default=7)

    assert C().x == 7
    with pytest.raises(TypeError):
        C(1)


def test_kw_only_attribute():
    @attr.s
    class C:
        x = attrib(kw_only=True)

    assert C(x=1).x == 1
    with pytest.raises(TypeError):
        C(1)


def test_alias_changes_init_parameter_name():
    @attr.s
    class C:
        _secret = attrib(alias="secret_value")

    assert C(secret_value=3)._secret == 3


def test_repr_false_hides_attribute():
    @attr.s
    class C:
        x = attrib()
        y = attrib(repr=False)

    r = repr(C(1, 2))
    assert "x=1" in r
    assert "y=" not in r


def test_repr_callable_formats_value():
    @attr.s
    class C:
        pw = attrib(repr=lambda v: "***")

    assert "pw=***" in repr(C("hunter2"))


def test_eq_false_excludes_from_equality():
    @attr.s
    class C:
        x = attrib()
        y = attrib(eq=False)

    assert C(1, 2) == C(1, 3)
    assert C(1, 2) != C(2, 2)


def test_eq_key_used_for_equality():
    @attr.s
    class C:
        name = attrib(eq=str.lower)

    assert C("ABC") == C("abc")


def test_order_key_used_for_ordering():
    @attr.s(order=True)
    class C:
        x = attrib(order=abs)

    assert C(-1) < C(2)
    assert C(-3) > C(2)


def test_metadata_available_on_fields():
    @attr.s
    class C:
        x = attrib(metadata={"unit": "kg"})

    assert attr.fields(C).x.metadata["unit"] == "kg"


def test_type_available_on_fields():
    @attr.s
    class C:
        x = attrib(type=int)

    assert attr.fields(C).x.type is int


def test_on_setattr_list_runs_on_assignment():
    @attr.s
    class C:
        x = attrib(
            converter=int,
            validator=attr.validators.gt(0),
            on_setattr=[attr.setters.convert, attr.setters.validate],
        )

    c = C(1)
    c.x = "5"
    assert c.x == 5
    with pytest.raises(ValueError):
        c.x = "-1"


def test_on_setattr_frozen_blocks_assignment():
    @attr.s
    class C:
        x = attrib(on_setattr=attr.setters.frozen)

    c = C(1)
    with pytest.raises(attr.exceptions.FrozenAttributeError):
        c.x = 2


def test_hash_false_excludes_from_hash():
    @attr.s(hash=True)
    class C:
        x = attrib()
        y = attrib(hash=False)

    assert hash(C(1, 2)) == hash(C(1, 3))


def test_without_decorator_attrib_does_nothing():
    class C:
        x = attrib(default=1)

    assert not hasattr(C, "__attrs_attrs__")
    assert C.x.__class__.__name__ == "_CountingAttr"


# ---------- Invalid inputs ----------

def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        attrib(convert=int)


def test_too_many_positional_arguments_raises_type_error():
    with pytest.raises(TypeError):
        attrib(*([None] * 16))


def test_hash_check_happens_before_factory_check():
    with pytest.raises(TypeError):
        attrib(hash="bad", factory="not callable")


def test_eq_order_check_happens_before_hash_check():
    with pytest.raises(ValueError):
        attrib(eq=False, order=True, hash="bad")


def test_factory_conflict_checked_before_callable():
    with pytest.raises(ValueError, match="mutually exclusive"):
        attrib(default=1, factory="not callable")


def test_non_callable_validator_list_item_fails_at_use():
    a = attrib(validator=[1])
    with pytest.raises(TypeError):
        a._validator(None, None, 1)


def test_non_callable_converter_list_item_fails_at_use():
    a = attrib(converter=[int, "bad"])
    with pytest.raises(TypeError):
        a.converter("1")
