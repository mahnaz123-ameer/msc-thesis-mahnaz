import pytest
from pydantic._internal._decorators import mro_for_bases


class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


def test_mro_for_bases_single_and_diamond():
    assert mro_for_bases((B,)) == (B, A, object)
    assert mro_for_bases((B, C)) == (B, C, A, object)
    assert mro_for_bases((D,)) == D.__mro__


def test_mro_for_bases_empty():
    assert mro_for_bases(()) == ()


def test_mro_for_bases_inconsistent_hierarchy_raises():
    # A before B conflicts with B.__mro__ = (B, A, object)
    with pytest.raises(TypeError, match="Inconsistent hierarchy"):
        mro_for_bases((A, B))
