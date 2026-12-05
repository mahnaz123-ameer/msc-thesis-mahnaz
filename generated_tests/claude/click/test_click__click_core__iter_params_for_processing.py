import pytest

from click.core import iter_params_for_processing


class FakeParam:
    def __init__(self, name, is_eager=False):
        self.name = name
        self.is_eager = is_eager

    def __repr__(self):
        return f"FakeParam({self.name!r}, eager={self.is_eager})"


def names(params):
    return [p.name for p in params]


def test_empty_inputs():
    assert iter_params_for_processing([], []) == []


def test_no_invocation_keeps_declaration_order():
    a, b, c = FakeParam("a"), FakeParam("b"), FakeParam("c")
    assert names(iter_params_for_processing([], [a, b, c])) == ["a", "b", "c"]


def test_invocation_order_takes_precedence():
    a, b, c = FakeParam("a"), FakeParam("b"), FakeParam("c")
    result = iter_params_for_processing([c, a, b], [a, b, c])
    assert names(result) == ["c", "a", "b"]


def test_invoked_params_come_before_non_invoked():
    a, b, c = FakeParam("a"), FakeParam("b"), FakeParam("c")
    result = iter_params_for_processing([c], [a, b, c])
    assert names(result) == ["c", "a", "b"]


def test_eager_params_come_first():
    a = FakeParam("a")
    b = FakeParam("b", is_eager=True)
    c = FakeParam("c")
    result = iter_params_for_processing([], [a, b, c])
    assert names(result) == ["b", "a", "c"]


def test_eager_before_invoked_non_eager():
    a = FakeParam("a")
    v = FakeParam("version", is_eager=True)
    result = iter_params_for_processing([a], [a, v])
    assert names(result) == ["version", "a"]


def test_eager_params_sorted_by_invocation():
    h = FakeParam("help", is_eager=True)
    v = FakeParam("version", is_eager=True)
    result = iter_params_for_processing([v, h], [h, v])
    assert names(result) == ["version", "help"]


def test_mixed_eager_and_invocation():
    a = FakeParam("a")
    b = FakeParam("b")
    e1 = FakeParam("e1", is_eager=True)
    e2 = FakeParam("e2", is_eager=True)
    result = iter_params_for_processing([b, e2, a], [a, e1, b, e2])
    assert names(result) == ["e2", "e1", "b", "a"]


def test_only_declared_params_are_returned():
    a, b = FakeParam("a"), FakeParam("b")
    extra = FakeParam("extra")
    result = iter_params_for_processing([extra, b], [a, b])
    assert names(result) == ["b", "a"]


def test_returns_new_list_and_does_not_mutate_input():
    a, b = FakeParam("a"), FakeParam("b")
    declaration = [a, b]
    result = iter_params_for_processing([b], declaration)
    assert isinstance(result, list)
    assert declaration == [a, b]
    assert result is not declaration


def test_duplicate_invocation_uses_first_occurrence():
    a, b = FakeParam("a"), FakeParam("b")
    result = iter_params_for_processing([b, a, b], [a, b])
    assert names(result) == ["b", "a"]


def test_single_param():
    a = FakeParam("a")
    assert iter_params_for_processing([a], [a]) == [a]


def test_tuple_sequences_are_accepted():
    a, b = FakeParam("a"), FakeParam("b")
    result = iter_params_for_processing((b,), (a, b))
    assert names(result) == ["b", "a"]


def test_param_without_is_eager_raises():
    with pytest.raises(AttributeError):
        iter_params_for_processing([], [object()])


def test_none_declaration_raises():
    with pytest.raises(TypeError):
        iter_params_for_processing([], None)


def test_invocation_without_index_raises():
    a = FakeParam("a")
    with pytest.raises(AttributeError):
        iter_params_for_processing(None, [a])
