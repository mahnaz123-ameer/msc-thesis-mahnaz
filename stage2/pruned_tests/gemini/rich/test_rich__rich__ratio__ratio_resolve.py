from types import SimpleNamespace
import pytest

from rich._ratio import ratio_resolve


def _edge(
    size: int | None = None,
    ratio: int = 1,
    minimum_size: int = 1,
):
    return SimpleNamespace(size=size, ratio=ratio, minimum_size=minimum_size)


def test_ratio_resolve_fixed_and_flexible_edges():
    edges = [
        _edge(size=20, ratio=1, minimum_size=1),
        _edge(size=None, ratio=1, minimum_size=1),
        _edge(size=None, ratio=3, minimum_size=1),
    ]
    result = ratio_resolve(100, edges)

    assert result[0] == 20
    assert sum(result) == 100
    assert result[2] > result[1]


def test_ratio_resolve_all_fixed_sizes():
    edges = [_edge(size=10), _edge(size=25)]
    assert ratio_resolve(100, edges) == [10, 25]


def test_ratio_resolve_enforces_minimum_size_constraint():
    edges = [
        _edge(size=None, ratio=1, minimum_size=30),
        _edge(size=None, ratio=9, minimum_size=1),
    ]
    result = ratio_resolve(100, edges)

    assert result[0] >= 30
    assert sum(result) == 100


def test_ratio_resolve_no_remaining_space_uses_minimum_sizes():
    edges = [
        _edge(size=60, ratio=1, minimum_size=1),
        _edge(size=None, ratio=1, minimum_size=5),
        _edge(size=None, ratio=1, minimum_size=0),
    ]
    result = ratio_resolve(50, edges)

    assert result == [60, 5, 1]


def test_ratio_resolve_empty_edges_edge_case():
    assert ratio_resolve(80, []) == []


def test_ratio_resolve_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        ratio_resolve(100, None)  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        ratio_resolve(100, [object()])  # type: ignore[list-item]

    with pytest.raises(ZeroDivisionError):
        ratio_resolve(100, [_edge(size=None, ratio=0, minimum_size=0)])
