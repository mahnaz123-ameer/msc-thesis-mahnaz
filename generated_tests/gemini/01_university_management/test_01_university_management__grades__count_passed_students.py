import pytest
from grades import count_passed_students


def test_count_passed_standard():
    """Test a standard list of marks with a mix of passes and fails."""
    # 35 (fail), 40 (pass), 45 (pass), 39 (fail), 100 (pass)
    marks = [35, 40, 45, 39, 100]
    assert count_passed_students(marks) == 3


def test_count_passed_all_pass():
    """Test when all students pass."""
    marks = [40, 50, 60, 75, 100]
    assert count_passed_students(marks) == 5


def test_count_passed_all_fail():
    """Test when all students fail."""
    marks = [0, 10, 25, 39]
    assert count_passed_students(marks) == 0


def test_count_passed_empty_list():
    """Test with an empty list of marks."""
    assert count_passed_students([]) == 0


def test_count_passed_boundary_values():
    """Test edge cases around the passing threshold of 40."""
    # Exactly 40 should pass, 39 should fail
    marks = [39, 40, 39.9, 40.0]
    # 40, 39.9 (fail), 40.0 -> Wait, 39.9 < 40, so 40 and 40.0 pass. Total 2.
    assert count_passed_students(marks) == 2


def test_count_passed_floats():
    """Test with floating point marks."""
    marks = [39.99, 40.01, 88.5, 22.1]
    assert count_passed_students(marks) == 2


def test_count_passed_invalid_inputs_type_error():
    """Test that passing non-iterable or invalid types raises TypeError."""
    with pytest.raises(TypeError):
        count_passed_students(None)

    with pytest.raises(TypeError):
        count_passed_students(12345)


def test_count_passed_incomparable_types_raises_error():
    """Test that lists containing incomparable types (e.g. strings and ints) raise TypeError."""
    with pytest.raises(TypeError):
        count_passed_students([40, "50", 30])
