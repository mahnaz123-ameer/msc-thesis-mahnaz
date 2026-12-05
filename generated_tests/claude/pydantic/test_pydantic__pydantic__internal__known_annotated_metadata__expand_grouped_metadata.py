import types

import pytest

from pydantic._internal._known_annotated_metadata import expand_grouped_metadata


class MyGroup:
    """Mimics annotated_types.GroupedMetadata protocol."""

    __is_annotated_types_grouped_metadata__ = True

    def __init__(self, *items):
        self.items = items

    def __iter__(self):
        return iter(self.items)


def test_plain_annotations_pass_through():
    anns = [1, 'a', int, None]
    assert list(expand_grouped_metadata(anns)) == anns


def test_empty_input():
    assert list(expand_grouped_metadata([])) == []


def test_returns_generator():
    result = expand_grouped_metadata([1])
    assert isinstance(result, types.GeneratorType)


def test_lazy_evaluation():
    def gen():
        yield 1
        raise RuntimeError('should not be reached on first next')

    it = expand_grouped_metadata(gen())
    assert next(it) == 1
    with pytest.raises(RuntimeError):
        next(it)


def test_grouped_metadata_is_expanded():
    result = list(expand_grouped_metadata([MyGroup('x', 'y')]))
    assert result == ['x', 'y']


def test_grouped_metadata_mixed_with_others():
    result = list(expand_grouped_metadata([0, MyGroup(1, 2), 3]))
    assert result == [0, 1, 2, 3]


def test_empty_group():
    assert list(expand_grouped_metadata([MyGroup()])) == []


def test_field_info_expanded():
    from pydantic.fields import FieldInfo
    from pydantic import Field

    fi = Field(gt=1, description='desc')
    assert isinstance(fi, FieldInfo)
    original_meta = list(fi.metadata)
    result = list(expand_grouped_metadata([fi]))
    assert result[:-1] == original_meta
    last = result[-1]
    assert isinstance(last, FieldInfo)
    assert last.metadata == []
    assert last.description == 'desc'
    # original is not mutated
    assert fi.metadata == original_meta
    assert last is not fi


def test_field_info_without_metadata():
    from pydantic import Field
    from pydantic.fields import FieldInfo

    fi = Field(description='x')
    result = list(expand_grouped_metadata([fi]))
    assert len(result) == 1
    assert isinstance(result[0], FieldInfo)


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        list(expand_grouped_metadata(5))


def test_string_input_iterates_characters():
    assert list(expand_grouped_metadata('ab')) == ['a', 'b']
