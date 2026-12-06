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


def test_empty_bases():
    assert mro_for_bases(()) == ()


def test_single_object_base():
    assert mro_for_bases((object,)) == (object,)


def test_single_base():
    assert mro_for_bases((A,)) == (A, object)


def test_single_derived_base():
    assert mro_for_bases((B,)) == (B, A, object)


def test_diamond_matches_python_mro():
    result = mro_for_bases((B, C))
    assert result == (B, C, A, object)

    class E(B, C):
        pass

    assert result == E.__mro__[1:]


def test_matches_python_mro_complex():
    class X:
        pass

    class Y:
        pass

    class Z(X, Y):
        pass

    class W(Y):
        pass

    class Final(Z, W):
        pass

    assert mro_for_bases((Z, W)) == Final.__mro__[1:]


def test_returns_tuple():
    assert isinstance(mro_for_bases((A,)), tuple)


def test_builtin_bases():
    assert mro_for_bases((int,)) == (int, object)
    assert mro_for_bases((dict,)) == (dict, object)


def test_already_resolved_class_as_base():
    assert mro_for_bases((D,)) == D.__mro__


def test_two_unrelated_bases():
    class P:
        pass

    class Q:
        pass

    assert mro_for_bases((P, Q)) == (P, Q, object)


def test_inconsistent_hierarchy_raises():
    with pytest.raises(TypeError, match="Inconsistent hierarchy"):
        mro_for_bases((A, B))


def test_inconsistent_order_raises():
    class X:
        pass

    class Y:
        pass

    class XY(X, Y):
        pass

    class YX(Y, X):
        pass

    with pytest.raises(TypeError):
        mro_for_bases((XY, YX))


def test_duplicate_base():
    with pytest.raises(TypeError):
        mro_for_bases((A, A))


def test_pydantic_model_base():
    from pydantic import BaseModel

    class M(BaseModel):
        pass

    assert mro_for_bases((M,)) == M.__mro__


def test_non_type_raises():
    with pytest.raises((TypeError, AttributeError)):
        mro_for_bases((1,))
