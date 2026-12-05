import copy
import pickle
import typing

import pytest

import attr
from attr.exceptions import FrozenInstanceError

from attr._make import make_class


# Module-level class so pickle can find it by name.
PickleMe = make_class("PickleMe", ["a", "b"])


# ---------- Normal cases: list / tuple of names ----------

def test_list_of_names_creates_attributes():
    C = make_class("C", ["x", "y"])
    c = C(1, 2)
    assert (c.x, c.y) == (1, 2)


def test_tuple_of_names_creates_attributes():
    C = make_class("C", ("x", "y"))
    assert [f.name for f in attr.fields(C)] == ["x", "y"]


def test_list_order_is_preserved():
    C = make_class("C", ["b", "a", "c"])
    assert [f.name for f in attr.fields(C)] == ["b", "a", "c"]


def test_attributes_from_list_are_mandatory():
    C = make_class("C", ["x"])
    with pytest.raises(TypeError):
        C()


def test_duplicate_names_in_list_are_collapsed():
    C = make_class("C", ["x", "x", "y"])
    assert [f.name for f in attr.fields(C)] == ["x", "y"]


def test_empty_list_creates_class_without_attributes():
    C = make_class("C", [])
    assert attr.fields(C) == ()
    assert C() == C()


def test_result_is_attrs_class():
    C = make_class("C", ["x"])
    assert isinstance(C, type)
    assert attr.has(C)


def test_class_name_is_set():
    assert make_class("Point", ["x"]).__name__ == "Point"


def test_repr_uses_class_name():
    C = make_class("Point", ["x", "y"])
    assert repr(C(1, 2)) == "Point(x=1, y=2)"


def test_each_call_returns_new_class():
    A = make_class("C", ["x"])
    B = make_class("C", ["x"])
    assert A is not B
    assert A(1) != B(1)


# ---------- Normal cases: dict of attr.ib ----------

def test_dict_of_attribs():
    C = make_class("C", {"x": attr.ib(default=1), "y": attr.ib(default=2)})
    c = C()
    assert (c.x, c.y) == (1, 2)


def test_dict_order_is_preserved():
    C = make_class("C", {"b": attr.ib(), "a": attr.ib()})
    assert [f.name for f in attr.fields(C)] == ["b", "a"]


def test_dict_attrib_options_are_honoured():
    C = make_class(
        "C",
        {
            "x": attr.ib(converter=int),
            "y": attr.ib(validator=attr.validators.instance_of(str)),
            "z": attr.ib(factory=list, repr=False),
        },
    )
    c = C("5", "s")
    assert c.x == 5
    assert c.z == []
    assert "z=" not in repr(c)
    with pytest.raises(TypeError):
        C("1", 2)


def test_empty_dict_creates_class_without_attributes():
    C = make_class("C", {})
    assert attr.fields(C) == ()


def test_attrs_field_values_accepted():
    import attrs as attrs_ns

    C = make_class("C", {"x": attrs_ns.field(default=3)})
    assert C().x == 3


# ---------- Annotations ----------

def test_annotations_from_types():
    C = make_class("C", {"x": attr.ib(type=int), "y": attr.ib(type=str)})
    assert C.__annotations__ == {"x": int, "y": str}
    assert attr.fields(C).x.type is int


def test_annotations_skip_untyped_attributes():
    C = make_class("C", {"x": attr.ib(type=int), "y": attr.ib()})
    assert C.__annotations__ == {"x": int}


def test_annotations_empty_for_list_of_names():
    C = make_class("C", ["x", "y"])
    assert C.__annotations__ == {}


def test_typing_get_type_hints_works():
    C = make_class("C", {"x": attr.ib(type=typing.List[int])})
    assert typing.get_type_hints(C) == {"x": typing.List[int]}


# ---------- Hooks taken out of the attrs dict ----------

def test_post_init_in_dict_is_used():
    def post(self):
        self.total = self.a + self.b

    C = make_class("C", {"a": attr.ib(), "b": attr.ib(), "__attrs_post_init__": post})
    assert C(1, 2).total == 3
    assert [f.name for f in attr.fields(C)] == ["a", "b"]


def test_pre_init_in_dict_is_used():
    calls = []

    def pre(self):
        calls.append("pre")

    C = make_class("C", {"a": attr.ib(), "__attrs_pre_init__": pre})
    C(1)
    assert calls == ["pre"]
    assert [f.name for f in attr.fields(C)] == ["a"]


def test_user_init_in_dict_used_with_init_false():
    def init(self, a):
        self.a = a * 10

    C = make_class("C", {"a": attr.ib(), "__init__": init}, init=False)
    assert C(1).a == 10


def test_user_init_in_dict_kept_with_auto_detect():
    def init(self, a):
        self.a = a * 10

    C = make_class("C", {"a": attr.ib(), "__init__": init}, auto_detect=True)
    assert C(1).a == 10


def test_user_init_in_dict_replaced_by_default():
    def init(self, a):
        self.a = a * 10

    C = make_class("C", {"a": attr.ib(), "__init__": init})
    assert C(1).a == 1


def test_hook_keys_are_removed_from_passed_dict():
    d = {"a": attr.ib(), "__attrs_post_init__": lambda self: None}
    make_class("C", d)
    assert "__attrs_post_init__" not in d
    assert "a" in d


def test_none_hooks_are_ignored():
    C = make_class("C", {"a": attr.ib(), "__attrs_post_init__": None})
    assert C(1).a == 1
    assert "__attrs_post_init__" not in C.__dict__


# ---------- class_body ----------

def test_class_body_adds_methods():
    C = make_class(
        "C", ["x"], class_body={"double": lambda self: self.x * 2, "KIND": "k"}
    )
    assert C(3).double() == 6
    assert C.KIND == "k"


def test_class_body_none_is_allowed():
    C = make_class("C", ["x"], class_body=None)
    assert C(1).x == 1


def test_class_body_is_not_mutated():
    body = {"KIND": "k"}
    make_class("C", ["x"], class_body=body)
    assert body == {"KIND": "k"}


def test_hook_in_attrs_overrides_class_body_hook():
    def body_post(self):
        self.src = "body"

    def attrs_post(self):
        self.src = "attrs"

    C = make_class(
        "C",
        {"a": attr.ib(), "__attrs_post_init__": attrs_post},
        class_body={"__attrs_post_init__": body_post},
    )
    assert C(1).src == "attrs"


def test_class_body_hook_used_when_not_in_attrs():
    def body_post(self):
        self.src = "body"

    C = make_class("C", ["a"], class_body={"__attrs_post_init__": body_post})
    assert C(1).src == "body"


def test_class_body_value_with_same_name_as_attribute():
    C = make_class("C", ["a"], class_body={"a": 5})
    assert [f.name for f in attr.fields(C)] == ["a"]
    assert C(1).a == 1


# ---------- bases ----------

def test_default_base_is_object():
    C = make_class("C", ["x"])
    assert C.__bases__ == (object,)


def test_custom_base_class():
    class Base:
        def hello(self):
            return "hi"

    C = make_class("C", ["x"], bases=(Base,))
    assert issubclass(C, Base)
    assert C(1).hello() == "hi"


def test_attrs_base_attributes_are_inherited():
    Base = make_class("Base", ["a"])
    Sub = make_class("Sub", ["b"], bases=(Base,))
    s = Sub(1, 2)
    assert (s.a, s.b) == (1, 2)
    assert [f.name for f in attr.fields(Sub)] == ["a", "b"]


def test_multiple_bases():
    class A:
        pass

    class B:
        pass

    C = make_class("C", ["x"], bases=(A, B))
    assert C.__mro__[1:3] == (A, B)


def test_exception_base_with_auto_exc():
    E = make_class("E", ["code"], bases=(Exception,), auto_exc=True)
    with pytest.raises(E) as info:
        raise E(5)
    assert info.value.code == 5


# ---------- Module and pickling ----------

def test_module_is_set_to_caller_module():
    C = make_class("C", ["x"])
    assert C.__module__ == __name__


def test_module_level_class_can_be_pickled():
    p = PickleMe(1, 2)
    assert pickle.loads(pickle.dumps(p)) == p


def test_instances_can_be_deep_copied():
    C = make_class("C", ["x"])
    c = C([1])
    d = copy.deepcopy(c)
    assert c == d
    assert c.x is not d.x


# ---------- Class name normalization ----------

def test_name_is_nfkc_normalized():
    # U+FB01 LATIN SMALL LIGATURE FI normalizes to "fi"
    assert make_class("\ufb01le", []).__name__ == "file"


def test_unicode_class_name_is_supported():
    C = make_class("Größe", ["wert"])
    assert C.__name__ == "Größe"
    assert C(3).wert == 3


def test_fullwidth_name_is_normalized():
    assert make_class("\uff21\uff22", []).__name__ == "AB"


# ---------- attributes_arguments passthrough ----------

def test_frozen_argument():
    C = make_class("C", ["x"], frozen=True)
    with pytest.raises(FrozenInstanceError):
        C(1).x = 2


def test_slots_argument():
    C = make_class("C", ["x"], slots=True)
    c = C(1)
    assert not hasattr(c, "__dict__")


def test_kw_only_argument():
    C = make_class("C", ["x"], kw_only=True)
    assert C(x=1).x == 1
    with pytest.raises(TypeError):
        C(1)


def test_repr_false_argument():
    C = make_class("C", ["x"], repr=False)
    assert repr(C(1)).startswith("<")


def test_default_eq_and_order_enabled():
    C = make_class("C", ["x"])
    assert C(1) == C(1)
    assert C(1) < C(2)


def test_eq_false_argument():
    C = make_class("C", ["x"], eq=False)
    assert C(1) != C(1)
    with pytest.raises(TypeError):
        C(1) < C(2)


def test_order_false_argument():
    C = make_class("C", ["x"], order=False)
    assert C(1) == C(1)
    with pytest.raises(TypeError):
        C(1) < C(2)


def test_cmp_false_disables_eq_and_order():
    C = make_class("C", ["x"], cmp=False)
    assert C(1) != C(1)
    with pytest.raises(TypeError):
        C(1) < C(2)


def test_cmp_true_enables_eq_and_order():
    C = make_class("C", ["x"], cmp=True)
    assert C(1) == C(1)
    assert C(1) < C(2)


def test_hash_from_frozen():
    C = make_class("C", ["x"], frozen=True)
    assert hash(C(1)) == hash(C(1))


def test_default_class_is_unhashable():
    C = make_class("C", ["x"])
    with pytest.raises(TypeError):
        hash(C(1))


def test_on_setattr_argument():
    C = make_class(
        "C",
        {"x": attr.ib(converter=int)},
        on_setattr=attr.setters.convert,
    )
    c = C("1")
    c.x = "5"
    assert c.x == 5


def test_no_on_setattr_hooks_by_default():
    C = make_class("C", {"x": attr.ib(converter=int)})
    c = C("1")
    c.x = "5"
    assert c.x == "5"


# ---------- Invalid inputs ----------

@pytest.mark.parametrize("value", [None, 42, "xy", {"x", "y"}, frozenset(["x"])])
def test_invalid_attrs_type_raises_type_error(value):
    with pytest.raises(TypeError, match="must be a dict or a list"):
        make_class("C", value)


def test_generator_attrs_raises_type_error():
    with pytest.raises(TypeError, match="must be a dict or a list"):
        make_class("C", (n for n in ["x"]))


def test_non_string_name_raises_type_error():
    with pytest.raises(TypeError):
        make_class(123, ["x"])


def test_none_name_raises_type_error():
    with pytest.raises(TypeError):
        make_class(None, ["x"])


def test_dict_with_non_attrib_value_raises():
    with pytest.raises((TypeError, AttributeError)):
        make_class("C", {"x": 1})


def test_cmp_with_eq_raises_value_error():
    with pytest.raises(ValueError):
        make_class("C", ["x"], cmp=True, eq=True)


def test_cmp_with_order_raises_value_error():
    with pytest.raises(ValueError):
        make_class("C", ["x"], cmp=False, order=False)


def test_eq_false_order_true_raises_value_error():
    with pytest.raises(ValueError):
        make_class("C", ["x"], eq=False, order=True)


def test_unknown_attributes_argument_raises_type_error():
    with pytest.raises(TypeError):
        make_class("C", ["x"], bogus=True)


def test_these_argument_conflicts():
    with pytest.raises(TypeError):
        make_class("C", ["x"], these={})


def test_invalid_bases_raise_type_error():
    with pytest.raises(TypeError):
        make_class("C", ["x"], bases=(1,))


def test_invalid_class_body_raises():
    with pytest.raises((TypeError, ValueError)):
        make_class("C", ["x"], class_body=[1, 2])


def test_mandatory_after_default_raises_value_error():
    with pytest.raises(ValueError):
        make_class("C", {"a": attr.ib(default=1), "b": attr.ib()})


def test_invalid_hash_value_raises_type_error():
    with pytest.raises(TypeError):
        make_class("C", ["x"], hash="yes")
