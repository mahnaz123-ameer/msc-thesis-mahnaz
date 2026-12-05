import pytest
from grades import is_second_class


@pytest.mark.parametrize(
    "cgpa, expected",
    [
        (3.0, True),
        (3.2, True),
        (3.49, True),
        (3.4999, True),
    ],
)
def test_is_second_class_normal_cases(cgpa, expected):
    """Test CGPA values that correctly fall within the second-class range [3.0, 3.5)."""
    assert is_second_class(cgpa) == expected


@pytest.mark.parametrize(
    "cgpa, expected",
    [
        (2.99, False),
        (2.0, False),
        (0.0, False),
        (3.5, False),
        (3.51, False),
        (4.0, False),
    ],
)
def test_is_second_class_edge_cases(cgpa, expected):
    """Test CGPA boundary values just outside the second-class range."""
    assert is_second_class(cgpa) == expected


@pytest.mark.parametrize(
    "invalid_cgpa",
    [
        "3.2",
        None,
        [3.2],
        {"cgpa": 3.2},
    ],
)
def test_is_second_class_invalid_inputs(invalid_cgpa):
    """Test that passing non-numeric types raises a TypeError."""
    with pytest.raises(TypeError):
        is_second_class(invalid_cgpa)
