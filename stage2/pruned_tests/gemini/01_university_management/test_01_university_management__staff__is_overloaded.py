import pytest
from staff import is_overloaded


def test_is_overloaded_normal_not_overloaded():
    """Workload is below the default maximum."""
    assert is_overloaded(15) is False


def test_is_overloaded_normal_overloaded():
    """Workload exceeds the default maximum."""
    assert is_overloaded(20) is True


def test_is_overloaded_edge_exact_max():
    """Workload is exactly equal to the default maximum (not overloaded)."""
    assert is_overloaded(18) is False


def test_is_overloaded_edge_just_above_max():
    """Workload is just above the default maximum."""
    assert is_overloaded(18.1) is True


def test_is_overloaded_edge_just_below_max():
    """Workload is just below the default maximum."""
    assert is_overloaded(17.9) is False


def test_is_overloaded_custom_max_not_overloaded():
    """Workload is below a custom maximum."""
    assert is_overloaded(10, max_workload=15) is False


def test_is_overloaded_custom_max_overloaded():
    """Workload exceeds a custom maximum."""
    assert is_overloaded(16, max_workload=15) is True


def test_is_overloaded_custom_max_exact():
    """Workload is equal to a custom maximum."""
    assert is_overloaded(15, max_workload=15) is False


def test_is_overloaded_zero_workload():
    """Zero workload should not be overloaded."""
    assert is_overloaded(0) is False


def test_is_overloaded_negative_workload():
    """Negative workload should not be overloaded."""
    assert is_overloaded(-5) is False


@pytest.mark.parametrize(
    "workload, max_workload, expected",
    [
        ("20", 18, True),  # String that might be coerced or compared depending on type
    ],
)
def test_is_overloaded_type_mismatch(workload, max_workload, expected):
    """Test behavior with invalid/unexpected types like strings."""
    with pytest.raises(TypeError):
        is_overloaded(workload, max_workload)
