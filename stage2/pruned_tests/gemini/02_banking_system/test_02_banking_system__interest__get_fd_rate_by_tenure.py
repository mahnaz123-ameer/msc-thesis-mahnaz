import pytest
from interest import get_fd_rate_by_tenure


@pytest.mark.parametrize(
    "tenure_months, expected_rate",
    [
        (3, 5.5),
        (5, 5.5),
        (6, 6.0),
        (11, 6.0),
        (12, 6.5),
        (23, 6.5),
        (24, 7.0),
        (35, 7.0),
        (36, 7.5),
        (60, 7.5),
        (120, 7.5),
    ],
)
def test_get_fd_rate_by_tenure_normal_cases(tenure_months, expected_rate):
    assert get_fd_rate_by_tenure(tenure_months) == expected_rate


@pytest.mark.parametrize(
    "tenure_months",
    [
        0,
        1,
        2,
        -1,
        -12,
    ],
)
def test_get_fd_rate_by_tenure_edge_cases_below_minimum(tenure_months):
    assert get_fd_rate_by_tenure(tenure_months) is None


def test_get_fd_rate_by_tenure_boundary_values():
    # Just below 3 months
    assert get_fd_rate_by_tenure(2) is None
    # Exactly 3 months
    assert get_fd_rate_by_tenure(3) == 5.5
    # Just below 6 months
    assert get_fd_rate_by_tenure(5) == 5.5
    # Exactly 6 months
    assert get_fd_rate_by_tenure(6) == 6.0
    # Just below 12 months
    assert get_fd_rate_by_tenure(11) == 6.0
    # Exactly 12 months
    assert get_fd_rate_by_tenure(12) == 6.5
    # Just below 24 months
    assert get_fd_rate_by_tenure(23) == 6.5
    # Exactly 24 months
    assert get_fd_rate_by_tenure(24) == 7.0
    # Just below 36 months
    assert get_fd_rate_by_tenure(35) == 7.0
    # Exactly 36 months
    assert get_fd_rate_by_tenure(36) == 7.5


@pytest.mark.parametrize(
    "invalid_input",
    [
        "12",
        None,
        12.5,
        [12],
    ],
)
def test_get_fd_rate_by_tenure_invalid_types(invalid_input):
    with pytest.raises(TypeError):
        get_fd_rate_by_tenure(invalid_input)
