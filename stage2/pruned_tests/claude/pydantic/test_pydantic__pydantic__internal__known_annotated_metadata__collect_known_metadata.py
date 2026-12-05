import pytest

from pydantic._internal._known_annotated_metadata import collect_known_metadata


def test_empty_input():
    assert collect_known_metadata([]) == ({}, [])


def test_unknown_annotations_go_to_remaining():
    known, remaining = collect_known_metadata(["foo", 1, ...])
    assert known == {}
    assert remaining == ["foo", 1, ...]


def test_ellipsis_remaining():
    known, remaining = collect_known_metadata([...])
    assert known == {}
    assert remaining == [Ellipsis]


def test_strict_instance_is_known():
    from pydantic.types import Strict

    known, remaining = collect_known_metadata([Strict()])
    assert known == {"strict": True}
    assert remaining == []


def test_strict_false_instance():
    from pydantic.types import Strict

    known, remaining = collect_known_metadata([Strict(False)])
    assert known == {"strict": False}
    assert remaining == []


def test_strict_class_used_without_instantiation():
    from pydantic.types import Strict

    known, remaining = collect_known_metadata([Strict])
    assert known.get("strict") is True
    assert remaining == []


def test_field_metadata_from_field_info():
    from pydantic import Field

    info = Field(gt=1, max_length=5)
    known, remaining = collect_known_metadata(info.metadata)
    assert known == {"gt": 1, "max_length": 5}
    assert remaining == []


def test_mix_known_and_unknown():
    from pydantic import Field

    info = Field(ge=0)
    known, remaining = collect_known_metadata([*info.metadata, "x"])
    assert known == {"ge": 0}
    assert remaining == ["x"]


def test_later_metadata_overrides_earlier():
    from pydantic.types import Strict

    known, _ = collect_known_metadata([Strict(True), Strict(False)])
    assert known == {"strict": False}


def test_none_values_removed():
    from pydantic.types import Strict

    s = Strict()
    s.__dict__["strict"] = None
    known, remaining = collect_known_metadata([s])
    assert known == {}
    assert remaining == []


def test_accepts_generator():
    known, remaining = collect_known_metadata(x for x in ["a", "b"])
    assert known == {}
    assert remaining == ["a", "b"]


def test_returns_tuple_of_dict_and_list():
    result = collect_known_metadata(["a"])
    assert isinstance(result, tuple)
    assert isinstance(result[0], dict)
    assert isinstance(result[1], list)


def test_plain_class_is_unknown():
    known, remaining = collect_known_metadata([int])
    assert known == {}
    assert remaining == [int]


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        collect_known_metadata(5)
