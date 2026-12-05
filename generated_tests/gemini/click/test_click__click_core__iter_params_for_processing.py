from click.core import iter_params_for_processing
import pytest


class DummyParameter:
    def __init__(self, name: str, is_eager: bool = False):
        self.name = name
        self.is_eager = is_eager

    def __repr__(self):
        return f"Param({self.name}, eager={self.is_eager})"


def test_iter_params_declaration_order_only():
    # If no parameters were invoked, declaration order is preserved
    p1 = DummyParameter("p1")
    p2 = DummyParameter("p2")
    p3 = DummyParameter("p3")

    declaration_order = [p1, p2, p3]
    invocation_order = []

    result = iter_params_for_processing(invocation_order, declaration_order)
    assert result == [p1, p2, p3]


def test_iter_params_invocation_order_takes_precedence():
    # Invocation order should re-shuffle parameters
    p1 = DummyParameter("p1")
    p2 = DummyParameter("p2")
    p3 = DummyParameter("p3")

    declaration_order = [p1, p2, p3]
    invocation_order = [p3, p1]

    result = iter_params_for_processing(invocation_order, declaration_order)
    # p3 and p1 were invoked in that order, p2 was not invoked.
    # Non-eager parameters maintain relative invocation order first, then uninvoked ones.
    assert result == [p3, p1, p2]


def test_iter_params_eagerness_sorting():
    # Eager parameters should be processed before non-eager parameters,
    # but invocation order takes precedence.
    p_normal1 = DummyParameter("normal1", is_eager=False)
    p_eager1 = DummyParameter("eager1", is_eager=True)
    p_normal2 = DummyParameter("normal2", is_eager=False)
    p_eager2 = DummyParameter("eager2", is_eager=True)

    declaration_order = [p_normal1, p_eager1, p_normal2, p_eager2]
    # Invoke normal2 before eager1
    invocation_order = [p_normal2, p_eager1]

    result = iter_params_for_processing(invocation_order, declaration_order)

    # Sort key logic: `not item.is_eager` means eager items (False) come before non-eager items (True).
    # Within the same eagerness tier, `invocation_order.index(item)` determines the order.
    # Eager tier (not item.is_eager == False):
    #   - p_eager1 (index 1 in invocation_order)
    #   - p_eager2 (not in invocation_order -> inf, declaration order: p_eager1 then p_eager2? Wait, sorted is stable)
    # Let's verify how sorted works with equal keys:
    # Key for p_eager1: (False, 1)
    # Key for p_eager2: (False, inf)
    # So eager items: p_eager1, then p_eager2.
    # Non-eager tier (not item.is_eager == True):
    #   - p_normal2 (index 0 in invocation_order) -> key: (True, 0)
    #   - p_normal1 (not in invocation_order -> inf) -> key: (True, inf)
    # So non-eager items: p_normal2, then p_normal1.
    # Final sorted order: [p_eager1, p_eager2, p_normal2, p_normal1]
    
    assert result == [p_eager1, p_eager2, p_normal2, p_normal1]


def test_iter_params_empty_inputs():
    assert iter_params_for_processing([], []) == []


def test_iter_params_invocation_order_contains_unknown_items():
    # If invocation order contains items not present in declaration order,
    # they won't be in the output because `sorted` only sorts `declaration_order`.
    p1 = DummyParameter("p1")
    p_extra = DummyParameter("extra")

    declaration_order = [p1]
    invocation_order = [p_extra, p1]

    result = iter_params_for_processing(invocation_order, declaration_order)
    assert result == [p1]
