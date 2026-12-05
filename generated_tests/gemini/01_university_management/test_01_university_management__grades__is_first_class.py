from grades import is_first_class
import pytest


def test_is_first_class_normal_cases():
    # CGPA clearly above 3.5
    assert is_first_class(3.8) is True
    assert is_first_class(4.0) is True

    # CGPA clearly below 3.5
    assert is_first_class(3.0) is False
    assert is_first_class(2.5) is False


def test_is_first_class_edge_cases():
    # Exactly 3.5 (boundary condition)
    assert is_first_class(3.5) is True

    # Just below 3.5
    assert is_first_class(3.49) is False
    assert is_first_class(3.499) is False

    # Just above 3.5
    assert is_first_class(3.51) is True

    # Extreme boundaries
    assert is_first_class(0.0) is False
    assert is_first_class(4.0) is True


def test_is_first_class_invalid_inputs():
    # Non-numeric inputs should raise a TypeError when compared
    with pytest.raises(TypeError):
        is_first_class("3.8")  # type: ignore

    with pytest.raises(TypeError):
        is_first_class(None)  # type: ignore
