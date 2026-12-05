import pytest
from grades import count_failed_students


def test_normal_case_mixed_marks():
    """Test a standard list of marks containing both passing and failing grades."""
    marks = [45, 39, 88, 20, 40, 15]
    # Failing marks (< 40): 39, 20, 15 -> count is 3
    assert count_failed_students(marks) == 3


def test_all_passed():
    """Test when all students passed (no marks below 40)."""
    marks = [40, 50, 75, 100]
    assert count_failed_students(marks) == 0


def test_all_failed():
    """Test when all students failed (all marks below 40)."""
    marks = [0, 15, 39, 38]
    assert count_failed_students(marks) == 4


def test_empty_list():
    """Test edge case with an empty list of marks."""
    assert count_failed_students([]) == 0


def test_boundary_values():
    """Test exact boundary condition around 40."""
    # 40 is a pass (not < 40), 39 is a fail (< 40), 0 is a fail
    marks = [40, 39, 0]
    assert count_failed_students(marks) == 2


def test_floating_point_marks():
    """Test with floating-point marks."""
    marks = [39.9, 40.0, 39.01, 35.5]
    # 39.9, 39.01, and 35.5 are < 40. 40.0 is not. Count is 3.
    assert count_failed_students(marks) == 3


def test_invalid_input_types():
    """Test that non-numeric types or invalid collections raise appropriate exceptions."""
    # Passing a non-iterable should raise a TypeError
    with pytest.raises(TypeError):
        count_failed_students(None)

    with pytest.raises(TypeError):
        count_failed_students(123)

    # Passing a list with non-comparable types should raise a TypeError during comparison
    with pytest.raises(TypeError):
        count_failed_students([40, "35", 50])
