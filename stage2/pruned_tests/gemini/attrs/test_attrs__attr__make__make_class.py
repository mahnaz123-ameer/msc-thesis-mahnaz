import pytest

from attr._make import attrib, make_class


def test_make_class_with_list_of_names():
    Point = make_class("Point", ["x", "y"])

    p1 = Point(1, 2)
    p2 = Point(1, 2)

    assert Point.__name__ == "Point"
    assert p1.x == 1
    assert p1.y == 2
    assert p1 == p2
    assert repr(p1) == "Point(x=1, y=2)"


def test_make_class_with_dict_of_attribs_and_annotations():
    User = make_class(
        "User",
        {
            "name": attrib(type=str),
            "age": attrib(type=int, default=18),
        },
    )

    u = User("Alice")
    assert u.name == "Alice"
    assert u.age == 18
    assert User.__annotations__ == {"name": str, "age": int}


def test_make_class_with_bases_and_class_body():
    class Mixin:
        def describe(self):
            return f"{self.x}:{self.y}"

    Widget = make_class(
        "Widget",
        ["x", "y"],
        bases=(Mixin,),
        class_body={"kind": "basic"},
    )

    w = Widget(3, 4)
    assert issubclass(Widget, Mixin)
    assert Widget.kind == "basic"
    assert w.describe() == "3:4"


def test_make_class_hooks_in_attrs_dict_and_forwarded_kwargs():
    events = []

    def pre_init(self):
        events.append("pre")

    def post_init(self):
        events.append("post")

    Item = make_class(
        "Item",
        {
            "val": attrib(),
            "__attrs_pre_init__": pre_init,
            "__attrs_post_init__": post_init,
        },
        frozen=True,
    )

    item = Item(10)
    assert item.val == 10
    assert events == ["pre", "post"]

    with pytest.raises(Exception):
        item.val = 20  # type: ignore[misc]


def test_make_class_empty_attrs_and_nfKC_normalization():
    Empty = make_class("Empty", [])
    e = Empty()
    assert repr(e) == "Empty()"

    # Fullwidth "Ａ" normalizes to ASCII "A" under NFKC
    Norm = make_class("\uff21", ["x"])
    assert Norm.__name__ == "A"
    assert Norm(5).x == 5


def test_make_class_invalid_attrs_type_raises_type_error():
    with pytest.raises(TypeError, match="attrs argument must be a dict or a list"):
        make_class("Bad", "not_a_collection")  # type: ignore[arg-type]

    with pytest.raises(TypeError, match="attrs argument must be a dict or a list"):
        make_class("Bad", 123)  # type: ignore[arg-type]


def test_make_class_invalid_name_or_bases_raises_type_error():
    with pytest.raises(TypeError):
        make_class(None, ["x"])  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        make_class("BadBases", ["x"], bases="not_a_tuple")  # type: ignore[arg-type]
