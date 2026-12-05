import pytest
from interest import calculate_penalty_for_early_fd_withdrawal


def test_default_penalty_rate():
    # effective rate 6% -> 100000 * 0.005 * 6 = 3000
    assert calculate_penalty_for_early_fd_withdrawal(100000, 7, 6) == pytest.approx(3000.0)


def test_custom_penalty_rate():
    # effective 5% -> 120000 * (5/1200) * 12 = 6000
    assert calculate_penalty_for_early_fd_withdrawal(120000, 7, 12, penalty_rate=2.0) == pytest.approx(6000.0)


def test_zero_penalty_rate():
    assert calculate_penalty_for_early_fd_withdrawal(12000, 12, 1, penalty_rate=0) == pytest.approx(120.0)


def test_rate_equal_to_penalty_gives_zero():
    assert calculate_penalty_for_early_fd_withdrawal(10000, 1.0, 12) == 0.0


def test_rate_below_penalty_clamped_to_zero():
    assert calculate_penalty_for_early_fd_withdrawal(10000, 0.5, 12) == 0.0


def test_zero_months_held():
    assert calculate_penalty_for_early_fd_withdrawal(10000, 7, 0) == 0.0


def test_result_rounded():
    result = calculate_penalty_for_early_fd_withdrawal(10000, 7.3, 5)
    assert result == round(result, 2)
    assert result == pytest.approx(10000 * (6.3 / 1200) * 5, abs=0.01)


def test_zero_principal_returns_none():
    assert calculate_penalty_for_early_fd_withdrawal(0, 7, 6) is None


def test_negative_principal_returns_none():
    assert calculate_penalty_for_early_fd_withdrawal(-1000, 7, 6) is None


def test_negative_months_returns_none():
    assert calculate_penalty_for_early_fd_withdrawal(10000, 7, -1) is None


def test_none_principal_raises():
    with pytest.raises(TypeError):
        calculate_penalty_for_early_fd_withdrawal(None, 7, 6)


def test_none_rate_raises():
    with pytest.raises(TypeError):
        calculate_penalty_for_early_fd_withdrawal(10000, None, 6)
